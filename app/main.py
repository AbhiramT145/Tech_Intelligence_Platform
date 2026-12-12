import time

from fastapi import FastAPI
from sqlalchemy import text

from app.database.database import Base, engine

# Import models BEFORE create_all()
from app.models.user import User
from app.models.repository import Repository
from app.models.search_history import SearchHistory
from app.models.github_repository import GitHubRepository

# Import routers
from app.api.users import router as user_router
from app.api.search import router as search_router
from app.api.dashboard import router as dashboard_router
from app.api.analytics import router as analytics_router
from app.api.web import router as web_router
from app.api.repository import router as repository_router
from app.api.github import router as github_router


Base.metadata.create_all(bind=engine)   



app = FastAPI(
    title="Tech_Intelligence_Platform",
    description="Backend API for the Tech_Intelligence_Platform",
    version="1.0.0",
)


@app.on_event("startup")
def startup():

    print("Waiting for PostgreSQL...")

    for attempt in range(10):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            print("PostgreSQL connected.")

            Base.metadata.create_all(bind=engine)

            print("Tables created successfully.")

            break

        except Exception:
            print(f"Database not ready... retry {attempt + 1}/10")
            time.sleep(3)

    else:
        raise RuntimeError("Could not connect to PostgreSQL.")


app.include_router(search_router)
app.include_router(user_router)
app.include_router(dashboard_router)
app.include_router(analytics_router)
app.include_router(web_router)
app.include_router(repository_router)
app.include_router(github_router)


@app.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": str(e)
        }