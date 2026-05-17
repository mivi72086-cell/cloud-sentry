import json
import requests
import time

MOCK_CLOUD_FILE = "mock_cloud.json"
INGEST_URL = "http://127.0.0.1:8080/api/metrics/ingest"
REPORT_URL = "http://127.0.0.1:8080/api/reports/waste"

def scan_infrastructure():
    print("🔍 [Cloud-Sentry Daemon] Initiating cloud infrastructure scan...")
    try:
        with open(MOCK_CLOUD_FILE, "r") as f:
            instances = json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: {MOCK_CLOUD_FILE} not found. Create the file first!")
        return

    print(f"📡 Found {len(instances)} active cloud resource profiles. Streaming telemetry...")
    
    for instance in instances:
        payload = {
            "instance_id": instance["instance_id"],
            "instance_type": instance["instance_type"],
            "owner_email": instance["owner_email"],
            "cpu_utilization": instance["average_cpu_utilization_pct"],
            "hourly_cost": instance["estimated_hourly_cost_usd"]
        }
        
        try:
            response = requests.post(INGEST_URL, json=payload)
            data = response.json()
            print(f"   ↳ Instance {payload['instance_id']} evaluated. Policy Verdict: {data['policy_verdict']}")
        except requests.exceptions.ConnectionError:
            print("⚠️ Error: Cannot connect to api.py server. Ensure it's running on port 8080!")
            return
        
        time.sleep(0.5) # Simulating network latency

def generate_financial_audit():
    print("\n📊 [Cloud-Sentry Auditor] Requesting optimization audit report...")
    try:
        response = requests.get(REPORT_URL)
        report = response.json()
        
        print("\n==================================================")
        print("💰 CLOUD COST OPTIMIZATION REPORT")
        print("==================================================")
        print(f"Flagged Wasteful Cloud Servers: {report['flagged_wasteful_instances_count']}")
        print(f"Projected Monthly Financial Savings: {report['projected_monthly_burn_savings_usd']}")
        print("--------------------------------------------------")
        print("Detailed Flagged Targets:")
        
        for item in report["details"]:
            print(f" 🔴 ID: {item['instance_id']} | Cost: ${item['hourly_cost']}/hr | Reason: {item['issue']}")
        print("==================================================")
        
    except Exception as e:
        print(f"❌ Failed to parse audit metadata: {e}")

if __name__ == "__main__":
    scan_infrastructure()
    generate_financial_audit()