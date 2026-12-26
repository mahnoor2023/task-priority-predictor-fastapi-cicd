import time

from fastapi import FastAPI, Request
from pydantic import BaseModel

from app.logger import get_logger
from app.model import predict_priority

logger = get_logger()
app = FastAPI(title="Task Priority Predictor API", version="1.0.0")

TASKS: list[dict] = []


class PredictRequest(BaseModel):
    title: str
    hours_left: int = 48


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    ms = round((time.time() - start) * 1000, 2)
    logger.info(f"{request.method} {request.url.path} -> {response.status_code} ({ms} ms)")
    return response


@app.get("/")
def home():
    return {"message": "API is running", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: PredictRequest):
    result = predict_priority(data.title, data.hours_left)
    task = {"title": data.title, "hours_left": data.hours_left, **result}
    TASKS.append(task)
    logger.info(f"Predicted {result['priority']} for '{data.title}'")
    return task


@app.get("/tasks")
def list_tasks():
    return {"count": len(TASKS), "tasks": TASKS}
