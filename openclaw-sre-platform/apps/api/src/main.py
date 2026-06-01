import asyncio
import logging
import os
import random
import time
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
from pydantic import BaseModel, Field
from pythonjsonlogger import jsonlogger

logger = logging.getLogger("openclaw.sre")
handler = logging.StreamHandler()
handler.setFormatter(jsonlogger.JsonFormatter("%(asctime)s %(levelname)s %(name)s %(message)s %(path)s %(status_code)s %(latency_ms)s"))
logger.addHandler(handler)
logger.setLevel(os.getenv("LOG_LEVEL", "INFO"))

app = FastAPI(title="OpenClaw SRE API", version="1.0.0")

REQUEST_COUNT = Counter("http_requests_total", "HTTP requests", ["method", "path", "status"])
REQUEST_LATENCY = Histogram("http_request_duration_seconds", "HTTP request latency", ["method", "path"], buckets=[0.05,0.1,0.2,0.3,0.5,1,2,5])
DEPENDENCY_LATENCY = Histogram("external_dependency_duration_seconds", "External dependency latency", ["dependency", "mode"])
DEPENDENCY_ERRORS = Counter("external_dependency_errors_total", "External dependency errors", ["dependency", "mode"])
FALLBACKS = Counter("fallback_responses_total", "Fallback responses served", ["reason"])
BUILD_INFO = Gauge("openclaw_build_info", "Build information", ["version", "env"])

state = {
    "latency_ms": int(os.getenv("LATENCY_MS", "20")),
    "error_rate": float(os.getenv("ERROR_RATE", "0")),
    "dependency_mode": os.getenv("DEPENDENCY_MODE", "healthy"),
}

BUILD_INFO.labels(version="1.0.0", env=os.getenv("APP_ENV", "local")).set(1)

class FailureMode(BaseModel):
    latency_ms: int = Field(ge=0, le=5000)
    error_rate: float = Field(ge=0, le=1)
    dependency_mode: Literal["healthy", "slow", "degraded", "down"]

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start = time.perf_counter()
    status = "500"
    try:
        response = await call_next(request)
        status = str(response.status_code)
        return response
    finally:
        elapsed = time.perf_counter() - start
        path = request.url.path
        REQUEST_COUNT.labels(request.method, path, status).inc()
        REQUEST_LATENCY.labels(request.method, path).observe(elapsed)
        logger.info("request_completed", extra={"path": path, "status_code": status, "latency_ms": round(elapsed * 1000, 2)})

async def call_external_dependency():
    mode = state["dependency_mode"]
    start = time.perf_counter()
    try:
        if mode == "healthy":
            await asyncio.sleep(0.03)
            return {"provider": "payments-sandbox", "status": "ok"}
        if mode == "slow":
            await asyncio.sleep(0.8)
            return {"provider": "payments-sandbox", "status": "slow"}
        if mode == "degraded":
            await asyncio.sleep(0.25)
            if random.random() < 0.35:
                raise RuntimeError("dependency timeout")
            return {"provider": "payments-sandbox", "status": "degraded"}
        raise RuntimeError("dependency unavailable")
    except Exception:
        DEPENDENCY_ERRORS.labels("payments-sandbox", mode).inc()
        FALLBACKS.labels("dependency_failure").inc()
        return {"provider": "payments-sandbox", "status": "fallback"}
    finally:
        DEPENDENCY_LATENCY.labels("payments-sandbox", mode).observe(time.perf_counter() - start)

@app.get("/")
async def root():
    await asyncio.sleep(state["latency_ms"] / 1000)
    if random.random() < state["error_rate"]:
        raise HTTPException(status_code=503, detail="simulated service error")
    dependency = await call_external_dependency()
    return {"service": "openclaw-sre-api", "status": "ok", "dependency": dependency, "failure_mode": state}

@app.get("/healthz")
async def healthz():
    return {"status": "healthy"}

@app.get("/readyz")
async def readyz():
    if state["dependency_mode"] == "down":
        return {"status": "ready_with_fallback"}
    return {"status": "ready"}

@app.post("/admin/failure-mode")
async def set_failure_mode(mode: FailureMode):
    state.update(mode.model_dump())
    logger.warning("failure_mode_updated", extra={"path": "/admin/failure-mode", "status_code": 200, "latency_ms": 0})
    return {"updated": state}

@app.post("/admin/reset")
async def reset_failure_mode():
    state.update({"latency_ms": 20, "error_rate": 0, "dependency_mode": "healthy"})
    return {"updated": state}

@app.get("/metrics")
async def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)
