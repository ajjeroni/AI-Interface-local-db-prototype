from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db
from app.routers import conversations


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("Database Initialized")
    yield
    print("Application shutting down")

app = FastAPI(title="Local AI Portal", lifespan=lifespan)

# register routers
app.include_router(conversations.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

