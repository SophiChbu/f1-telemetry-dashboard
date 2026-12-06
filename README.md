# F1    Telemetry Dashboard

End-to-end Formula 1 data platform that collects race data, stores it, and visualizes it in an interactive dashboard.

> **Work in progress** - currently bulding the data pipeline.

##  Architecture 

```
OpenF1 API  →  Python data pipeline  →  PostgreSQL  →  Spring Boot REST API  →  Angular dashboard
```

| Layer | Technology | Status |
|---|---|---|
| Data pipeline | Python, requests, pandas | 🔄 In progress |
| Database | PostgreSQL | ⏳ Planned |
| Backend | Java, Spring Boot | ⏳ Planned |
| Frontend | Angular | ⏳ Planned |

## Why this design?

The OpenF1 API restricts free access during live F1 sessions. Instead of depending on the API at runtime, thee pipeline downloads the data once  and stores it in a databasee, so the dashboard always works.

## Data source 

Data poviden by [OpenF1](https://openf1.org), a free and open-source F1 API. Historical data available from 2023 onwards.

## Getting started (data pipeline)

```bash
cd data-pipeline
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python primer_analisis.py
```

## Author

**Sophia Contreras** — Systems Engineering student at Universidad El Bosque
[LinkedIn](https://www.linkedin.com/in/sophia-contreras-dev/)

