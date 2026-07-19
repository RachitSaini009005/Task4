from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

from app.core.rate_limit import limiter

from app.database import Base, engine

from app.routers import task_router
from app.routers import comment_router
from app.routers import report_router
from app.routers import notification_router


app = FastAPI(
    title="Task Management API",
    version="1.0.0"
)


# -------------------------------
# Rate Limiting
# -------------------------------

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)


# -------------------------------
# CORS
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------
# Routers
# -------------------------------

app.include_router(
    task_router.router,
    prefix="/api/tasks",
    tags=["Tasks"]
)

app.include_router(
    comment_router.router,
    prefix="/api",
    tags=["Comments"]
)

app.include_router(
    report_router.router,
    prefix="/api",
    tags=["Reports"]
)

app.include_router(
    notification_router.router,
    prefix="/api",
    tags=["Notifications"]
)


# -------------------------------
# Health Check
# -------------------------------

@app.get("/")
def health_check():

    return {
        "success": True,
        "message": "API is running"
    }
