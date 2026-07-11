# Flight Telemetry Analytics Platform

End-to-end pipeline for processing and analyzing NASA DASHlink aircraft flight data. Covers data ingestion, feature engineering, anomaly detection with ML, a REST API, and an interactive dashboard.

---

## What it does

Takes raw NPZ telemetry data (99,837 flights, 20 sensor parameters, 160 timesteps each) and runs it through:

- Feature extraction — 82 statistical features per flight (mean, std, min, max, etc.)
- SQLite storage with a normalized schema
- Three ML models for anomaly classification
- FastAPI backend with prediction endpoints
- Plotly Dash dashboard with 3D visualization and data explorer

---

## Results

| Model            |  Accuracy  | F1-Score   |
|------------------|------------|------------|
| Isolation Forest | 86.81%     | 0.3383     |
| Random Forest    | 95.11%     | 0.7091     |
| Gradient Boosting| **96.13%** | **0.7919** |

Dataset breakdown: 89.81% nominal flights, 10.19% anomalous (3 anomaly types)

---

## Stack

- **Data**: NumPy, Pandas, Parquet
- **ML**: scikit-learn (Isolation Forest, Random Forest, Gradient Boosting)
- **API**: FastAPI + Uvicorn
- **Dashboard**: Plotly Dash + Dash Bootstrap Components
- **DB**: SQLite via SQLAlchemy
- **Tests**: pytest

---

## Setup

```bash
git clone <repo-url>
cd flight_telemetry_platform
pip install -r requirements.txt
```

You'll need the dataset file at `../TELEMENTRY/DASHlink_full_fourclass_raw_comp.npz` (not included — download from NASA DASHlink).

---

## Running the pipeline

Run phases in order:

```bash
python scripts/phase1_dataset_loader.py   # load + inspect dataset
python scripts/phase2_preprocessing.py    # extract features → parquet
python scripts/phase3_database.py         # load into SQLite
python scripts/phase4_analytics.py        # compute metrics
python scripts/phase7_ml_models.py        # train models
python scripts/phase8_reports.py          # generate reports
```

Or run everything at once:

```bash
python scripts/run_all_phases.py
```

---

## Starting the services

```bash
# API (port 8000)
python backend/api.py

# Dashboard (port 8060)
python dashboards/app_unified.py
```

On Windows you can use the batch files:

```
start_api.bat
start_unified_platform.bat
```

---

## API endpoints

|Method|      Route      |                Description                       |
|------|-----------------|--------------------------------------------------|
| GET  | `/flights`      | list flights, supports pagination + label filter |
| GET  | `/flights/{id}` | single flight                                    |
| GET  | `/statistics`   | dataset stats                                    |
| GET  | `/anomalies`    | anomalous flights only                           |
| POST | `/predict`      | run anomaly prediction                           |
| GET  | `/report`       | download HTML report                             |
| GET  | `/health`       | health check                                     |

Swagger docs at `http://localhost:8000/docs`

---

## Project structure

```
flight_telemetry_platform/
├── backend/
│   └── api.py
├── dashboards/
│   ├── app.py              # basic dashboard (port 8050)
│   ├── app_3d.py           # 3D viz only (port 8051)
│   └── app_unified.py      # full platform (port 8060)
├── data/
│   ├── processed/          # generated, not tracked
│   └── dataset_summary.json
├── database/
│   └── schema.json
├── models/
│   └── model_results.json  # pkl files not tracked
├── reports/
│   └── analytics_metrics.json
├── scripts/
│   ├── phase1_dataset_loader.py
│   ├── phase2_preprocessing.py
│   ├── phase3_database.py
│   ├── phase4_analytics.py
│   ├── phase7_ml_models.py
│   ├── phase8_reports.py
│   └── run_all_phases.py
├── tests/
├── requirements.txt
├── pytest.ini
├── Dockerfile
└── docker-compose.yml
```

---

## Tests

```bash
pytest tests/
pytest tests/ --cov=scripts --cov-report=term-missing
```

87 tests across unit, integration, and API endpoint coverage.

---

## Docker

```bash
docker-compose up -d
```

Services: API on 8000, dashboard on 8050.

---

## Dataset










NASA DASHlink — public aviation safety dataset. Flight data recorded during final approach phase (160-second windows, 20 parameters).

- Paper: [NASA DASHlink](https://c3.ndc.nasa.gov/dashlink/)
- Format: NPZ compressed NumPy arrays
- Shape: `(99837, 160, 20)`
