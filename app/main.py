from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.database.database import Base, engine

from app.models import User, ContestRating

from app.api.routes.health import router as health_router
from app.api.routes.profile import router as profile_router
from app.api.routes.users import router as users_router
from app.api.routes.analytics import router as analytics_router
from app.api.routes.rating_history import (
    router as rating_history_router
)
from app.api.routes.compare import (
    router as compare_router
)
from app.api.routes.problem_analytics import (
    router as problem_analytics_router
)
from app.api.routes.contest_performance import (
    router as contest_performance_router
)


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="CP Analytics API",
    description="Competitive Programming Analytics Platform",
    version="1.0.0"
)


app.mount(
    "/static",
    StaticFiles(
        directory="app/static"
    ),
    name="static"
)


app.include_router(
    health_router
)

app.include_router(
    profile_router
)

app.include_router(
    users_router
)

app.include_router(
    analytics_router
)

app.include_router(
    rating_history_router
)

app.include_router(
    compare_router
)

app.include_router(
    problem_analytics_router
)

app.include_router(
    contest_performance_router
)


@app.get("/")
def root():

    return {
        "message":
            "CP Analytics API is running"
    }


@app.get("/dashboard")
def dashboard():

    return FileResponse(
        "app/static/index.html"
    )