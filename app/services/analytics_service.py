from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.repository import Repository


def get_dashboard_stats(db: Session):

    total_repositories = db.query(Repository).count()

    total_stars = (
        db.query(func.sum(Repository.stars)).scalar()
        or 0
    )

    total_languages = (
        db.query(Repository.language)
        .filter(Repository.language.isnot(None))
        .distinct()
        .count()
    )

    top_repository = (
        db.query(Repository)
        .order_by(Repository.stars.desc())
        .first()
    )

    top_repository_data = None

    if top_repository:
        top_repository_data = {
            "repository_name": top_repository.repository_name,
            "owner": top_repository.owner,
            "stars": top_repository.stars,
            "language": top_repository.language,
            "repository_url": top_repository.repository_url,
        }

    return {
        "total_repositories": total_repositories,
        "total_stars": total_stars,
        "total_languages": total_languages,
        "top_repository": top_repository_data,
    }


def get_top_repositories(
    db: Session,
    limit: int = 10
):

    repositories = (
        db.query(Repository)
        .order_by(Repository.stars.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "repository_name": repo.repository_name,
            "owner": repo.owner,
            "stars": repo.stars,
            "language": repo.language,
            "repository_url": repo.repository_url,
        }
        for repo in repositories
    ]


def get_language_distribution(db: Session):

    results = (
        db.query(
            Repository.language,
            func.count().label("count")
        )
        .filter(Repository.language.isnot(None))
        .group_by(Repository.language)
        .order_by(func.count().desc())
        .all()
    )

    return [
        {
            "language": language,
            "count": count,
        }
        for language, count in results
    ]