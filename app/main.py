from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title = settings.APP_NAME,
    description="Production ready URL shortener API built with FastAPI and PostgreSQL.",
    version = settings.VERSION
)


@app.get("/")

def root():
    return {
        "message" : "Welcome to shortlink API"
    }

@app.get("/health")
def health():
    return {
        "status" : "healthy"
    }

from app.core.config import settings

print(settings.DATABASE_URL)