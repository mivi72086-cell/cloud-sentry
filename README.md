# 🧹 Cloud-Sentry: Automated Infrastructure Optimization & Financial Telemetry Daemon

## 🔴 The Unsolved Industry Pain Point
In modern cloud architectures (AWS, GCP, Azure), developers constantly spin up large, compute-heavy testing resources and forget to decommission them. 
* **The Cost:** Idle instances, "orphaned" servers without proper owner tags, and baseline compute waste account for up to **30% of total corporate cloud expenditures**, costing organizations thousands of dollars in unnecessary operational burn.

## 🟢 The Solution: Cloud-Sentry
`Cloud-Sentry` is a lightweight, decoupled microservice that automates cloud resource audits. It mimics a background infrastructure daemon, parsing server utilization streams into a relational analytical backend to flag financial waste and auto-calculate projected monthly structural savings.

### Core Architectural Features:
1. **Telemetry Parsing Daemon:** Ingests raw cloud metadata matrix arrays (simulating AWS EC2/RDS profiles) and streams system performance logs under network latency controls.
2. **Deterministic Governance API:** A FastAPI processing engine that maps resource metadata against strict utilization baselines (e.g., flags resources with <5% average CPU activity).
3. **Relational State Inventory:** Maintains a persistent SQLite record tracking resource IDs, asset ownership accountability, and active infrastructure classifications.
4. **Financial Forecasting Engine:** Aggregates active hourly operational rates to project real-time, 30-day corporate runway optimization analytics.

---

## 📊 System Architecture Diagram

```text
[ Cloud Environment ] ──> (mock_cloud.json Telemetry Profiles)
                                    │
                                    ▼
                          [ janitor_core.py ]
                       (Infrastructure Scanner)
                                    │
                         (HTTP POST / JSON Payload)
                                    ▼
                           [ api.py Backend ]
                        (FastAPI Ingestion Engine)
                                    │
                                    ▼
                       [ infrastructure_state.db ]
                            (SQLite Layer)
                                    │
                         (Algorithmic Audit Run)
                                    ▼
                 💰 [ Financial Optimization Report ]
                    (Calculated Monthly Cost Reductions)