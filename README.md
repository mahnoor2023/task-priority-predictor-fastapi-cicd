# Task Priority Predictor API

A FastAPI project covering:
- **FastAPI for ML Deployment:** `/predict` endpoint for task priority & confidence scoring
- **Logging & Monitoring:** Custom logger + HTTP middleware tracking latency and status codes
- **CI/CD:** GitHub Actions running `ruff` linting and `pytest` unit tests
- **Containerization:** `Dockerfile` for reproducible local runs

## Run Locally
```bash
ruff check .
python -m pytest -v
uvicorn app.main:app --reload
