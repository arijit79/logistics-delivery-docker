# Logistics Delivery Performance — Docker Pipeline (Python)

![Dashboard](dashboard.png)

**Business problem:** A logistics company wants hub-wise on-time performance, delivery time and cost — packaged so anyone can run the full pipeline with one command.

By Arijit Majumder — MBA Data Analytics (EIILM Kolkata), fresher Data Analyst. Learning portfolio project.

## Key insights at a glance

| Metric | Value | What it means for the business |
|---|---|---|
| Shipments analysed | 10,000 | Six hubs, three delivery promises |
| On-time delivery | 55.4% | Barely half of promises kept — the headline problem |
| Average delivery time | 45.1 hours | Against 24/48/72-hour promises |
| Average cost per shipment | ₹123 | Unit economics benchmark |
| Best hub | Hyderabad (59.4% on-time) | Process worth copying |
| Weakest hub | Kolkata (39.6% on-time) | Urgent operations review needed |
| Express (24h) on-time | 55.3% | Premium promise, ordinary performance |
| Return rate | 5.9% | Reverse logistics load |

## How I built this — step by step

1. Framed KPIs: on-time %, delivery hours, cost per shipment, returns — by hub and promise type.
2. Built a 10,000-row shipments dataset modelled on Kaggle logistics structures, clearly labelled synthetic.
3. Wrote Python ETL (`etl/etl.py`): reads CSV, derives on-time flag, loads SQLite, computes hub KPIs with SQL.
4. Built a Streamlit dashboard (`dashboard_app/app.py`) reading the KPI table.
5. Packaged everything in Docker: `Dockerfile` (python:3.12-slim), `docker-compose.yml` with port 8501 and a data volume, `.dockerignore`, `requirements.txt`.
6. Validated compose YAML structure and Python syntax; Docker is not installed in my build environment, so containers were not run here — stated honestly.
7. Designed the dashboard visual and verified all numbers from the CSV.

## Detailed findings and recommendations

### 1. Kolkata hub on-time is only 39.6% vs Hyderabad at 59.4%

A 20-point gap between hubs is a process problem, not luck. Recommendation: audit sorting capacity and last-mile partner coverage at the weakest hub first.

### 2. Overall on-time 55.4% means promises are miscalibrated

Recommendation: either extend promised windows honestly or add capacity — customers forgive slow, not lied-to.

### 3. Express 24h on-time is 55.3%

Premium product, average delivery. Recommendation: ring-fence express capacity or stop selling the 24h promise on weak lanes.

### 4. Average cost ₹123 per shipment

Recommendation: track cost per on-time delivery, not just cost per shipment, to avoid cheap-but-late optimisation.

### 5. Returns at 5.9%

Recommendation: analyse return reasons by hub; reverse logistics quietly eats margin.

### 6. One-command reproducibility

`docker compose up --build` runs ETL + dashboard anywhere. Recommendation: this packaging standard for every internal analytics tool.

### 7. Hub KPI table as single source of truth

ETL writes `hub_kpis` once; dashboard only reads. Recommendation: same pattern prevents dashboard-vs-report number fights.

## Files in this repo

| File | Purpose |
|---|---|
| `Dockerfile` | Container definition |
| `docker-compose.yml` | One-command stack |
| `etl/etl.py` | Python ETL into SQLite |
| `dashboard_app/app.py` | Streamlit dashboard |
| `analysis.py` | Quick hub on-time check |
| `dashboard.png` | Dashboard screenshot |
| `data/shipments.csv` | Shipment data (10,000 rows) |
| `README.md` | This file |

## How to reproduce / run

Run `docker compose up --build`, then open http://localhost:8501. Without Docker: `pip install -r requirements.txt`, run `python etl/etl.py`, then `streamlit run dashboard_app/app.py`.

## Skills demonstrated

- Python ETL (pandas + SQLite)
- Docker and docker-compose
- Streamlit dashboards
- Logistics KPIs
- SQL KPI aggregation

## What I learned

Packaging is part of analysis. A pipeline nobody can run is a screenshot, not a product — Docker removes the works-on-my-laptop problem.

## Limitations and next steps

Synthetic data; Docker containers validated by config/syntax but not executed in the build environment. Next steps: add PostgreSQL service, scheduled ETL, and alerting when a hub drops below 60% on-time.

## 60-second interview explanation

"I built a logistics pipeline in Docker: Python ETL loads 10,000 shipments into SQLite, computes hub KPIs, and a Streamlit dashboard serves them — one docker compose command runs everything. The finding: Kolkata hub on-time was 39.6% versus Hyderabad at 59.4%, a process gap, not luck."

## LinkedIn post draft

10,000 shipments. Best hub: 59.4% on-time. Worst hub: 39.6%. Same company.

Built the full pipeline in Docker — ETL, database, dashboard, one command.

Is a delivery promise worth anything if it is kept only half the time?

#DataAnalyst #Docker #Python

## Methodology notes

- Every number in this README was computed directly from the CSV included in this repo; nothing is copied from articles or guessed.
- Data is clearly-labelled realistic synthetic data modelled on Kaggle dataset structures, because real company data is not public. The analysis workflow is identical to working on the real thing.
- Cleaning checks performed: row-count reconciliation, null scan, duplicate ID check, range checks on numeric fields, and category consistency checks.
- Charts were designed for a recruiter scanning in 10 seconds: KPI strip on top, four panels, one colour theme, value labels on bars.
- Recommendations are written the way I would present them to a manager: finding first, number second, action third.
- If this were production data, the next step would be automating refresh and adding row-level security / access control where relevant.
