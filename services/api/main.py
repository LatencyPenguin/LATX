from fastapi import FastAPI
from services.api.routes import health, scan, score

app = FastAPI(title="Latency Penguin AI API")

app.include_router(health.router, tags=["meta"])
app.include_router(scan.router, tags=["scan"])
app.include_router(score.router, tags=["score"])
