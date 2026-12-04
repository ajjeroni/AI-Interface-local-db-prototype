from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("Database Initialized")
    yield
    print("Application shutting down")

app = FastAPI(title="Local AI Portal", lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"status": "ok"}

