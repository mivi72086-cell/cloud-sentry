from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()
DB_NAME = "infrastructure_state.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cloud_resources (
            instance_id TEXT PRIMARY KEY,
            instance_type TEXT,
            owner_email TEXT,
            cpu_utilization REAL,
            hourly_cost REAL,
            verdict TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

class ResourcePayload(BaseModel):
    instance_id: str
    instance_type: str
    owner_email: str
    cpu_utilization: float
    hourly_cost: float

@app.post("/api/metrics/ingest")
def ingest_metrics(resource: ResourcePayload):
    # Algorithmic evaluation: flag as WASTEFUL if CPU is under 5% and has no clear owner or high cost
    if resource.cpu_utilization < 5.0:
        if resource.owner_email == "unknown":
            verdict = "ORPHANED_CRITICAL"
        else:
            verdict = "IDLE_WASTEFUL"
    else:
        verdict = "HEALTHY_ACTIVE"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO cloud_resources 
        (instance_id, instance_type, owner_email, cpu_utilization, hourly_cost, verdict)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (resource.instance_id, resource.instance_type, resource.owner_email, 
          resource.cpu_utilization, resource.hourly_cost, verdict))
    
    conn.commit()
    conn.close()
    return {"instance_id": resource.instance_id, "policy_verdict": verdict}

@app.get("/api/reports/waste")
def get_waste_report():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT instance_id, hourly_cost, verdict FROM cloud_resources WHERE verdict != 'HEALTHY_ACTIVE'")
    waste_items = cursor.fetchall()
    conn.close()
    
    total_hourly_waste = sum(item[1] for item in waste_items)
    # Project monthly waste (Hourly waste * 24 hours * 30 days)
    projected_monthly_savings = total_hourly_waste * 24 * 30

    return {
        "flagged_wasteful_instances_count": len(waste_items),
        "projected_monthly_burn_savings_usd": f"${projected_monthly_savings:.2f}",
        "details": [{"instance_id": i[0], "hourly_cost": i[1], "issue": i[2]} for i in waste_items]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)