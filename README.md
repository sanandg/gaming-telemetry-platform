# 🎮 Enterprise Gaming Data Platform (High-Velocity)

### 🚀 Senior DE Portfolio Project
This repository demonstrates a production-scale architecture for **iGaming/Fintech** telemetry, focusing on **Fraud Detection** and **Revenue KPIs**.

### 🛠️ Tech Stack & Signals
* **Real-time Streaming:** Redpanda (Kafka) for event ingestion.
* **Risk Analytics:** Python-based Velocity Engine for **Fraud Detection**.
* **Data Modeling (dbt):** Specialized models for **LTV (Lifetime Value)** and **Churn Rate** tracking.
* **Storage:** ClickHouse for sub-second OLAP on high-volume consumer data.
* **Orchestration:** Airflow DAGs for batch re-processing and schema maintenance.

### 📈 Business Logic Implemented
1.  **Anti-Fraud:** Real-time identification of bot-like behavior based on event velocity and IP-repetition.
2.  **Financial Integrity:** Handling microtransactions with a "Bronze-Silver-Gold" medallion architecture.
3.  **Growth Metrics:** Automated calculation of **Retention** and **ARPU** (Average Revenue Per User).

### 🖥️ Deployment
`docker-compose up -d`  
The system will initialize the Redpanda broker and the ClickHouse warehouse automatically.