from fastapi import FastAPI
from app.config import settings


app=FastAPI(
        title=settings.app_name,
        description="A task management REST API built with FastAPI + SQLModel.",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc"
)


@app.get("/",tags=["Health"])
async def root():
    """Health check endpoint."""
    return {"status": "ok", "app":settings.app_name}
