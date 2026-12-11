from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.github_repository import GitHubRepository


router = APIRouter(
    prefix="/github",
    tags=["GitHub"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/repositories")
def get_repositories():

    db = SessionLocal()

    repositories = (
        db.query(GitHubRepository)
        .order_by(GitHubRepository.stars.desc())
        .all()
    )

    db.close()

    return repositories