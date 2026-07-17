from fastapi import FastAPI

app = FastAPI(
    title = "Shortlink API",
    description="Production ready URL shortener API built with FastAPI and PostgreSQL.",
    version="1.0.0",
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