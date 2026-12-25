import asyncio
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import router as auth_router
from app.api.matches import router as matches_router
from app.api.balls import router as balls_router
from app.api.predictions import router as predictions_router
from app.websockets.routes import router as websocket_router
from app.services.simulator import run_demo_simulator
from app.database.init_db import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()

    simulator_task = asyncio.create_task(run_demo_simulator())

    yield

    simulator_task.cancel()

    try:
        await simulator_task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="Krikbuzz Live API",
    description="Real-time AI-powered cricket match centre",
    version="1.0.0",
    lifespan=lifespan
)

cors_origins = os.getenv("CORS_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in cors_origins],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to Krikbuzz Live",
        "project": "Real-Time Cricket Match Centre",
        "status": "running"
    }


@app.get("/api/health")
async def health():
    return {"status": "ok"}


app.include_router(auth_router)
app.include_router(matches_router)
app.include_router(balls_router)
app.include_router(predictions_router)
app.include_router(websocket_router)
