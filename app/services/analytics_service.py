from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.github_repository import GitHubRepository


def get_dashboard_stats(db: Session):
    """
    Returns overall statistics about the collected GitHub repositories.
    """

    total_repositories = db.query(GitHubRepository).count()

    total_stars = (
        db.query(func.sum(GitHubRepository.stars)).scalar()
        or 0
    )

    total_forks = (
        db.query(func.sum(GitHubRepository.forks)).scalar()
        or 0
    )

    average_stars = (
        db.query(func.avg(GitHubRepository.stars)).scalar()
        or 0
    )

    average_forks = (
        db.query(func.avg(GitHubRepository.forks)).scalar()
        or 0
    )

    average_ratio = (
        db.query(func.avg(GitHubRepository.star_fork_ratio)).scalar()
        or 0
    )

    language_diversity = (
        db.query(GitHubRepository.language)
        .filter(GitHubRepository.language.isnot(None))
        .distinct()
        .count()
    )

    top_repository = (
        db.query(GitHubRepository)
        .order_by(GitHubRepository.stars.desc())
        .first()
    )

    top_repository_data = None

    if top_repository:
        top_repository_data = {
            "name": top_repository.name,
            "owner": top_repository.owner,
            "stars": top_repository.stars,
            "forks": top_repository.forks,
            "language": top_repository.language,
            "star_fork_ratio": top_repository.star_fork_ratio,
            "url": top_repository.html_url,
        }

    return {
        "total_repositories": total_repositories,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "average_stars": round(float(average_stars), 2),
        "average_forks": round(float(average_forks), 2),
        "average_star_fork_ratio": round(float(average_ratio), 2),
        "language_diversity": language_diversity,
        "top_repository": top_repository_data,
    }


def get_top_repositories(db: Session, limit: int = 10):
    """
    Returns the most starred repositories.
    """

    repositories = (
        db.query(GitHubRepository)
        .order_by(GitHubRepository.stars.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "name": repo.name,
            "owner": repo.owner,
            "stars": repo.stars,
            "forks": repo.forks,
            "language": repo.language,
            "star_fork_ratio": repo.star_fork_ratio,
            "url": repo.html_url,
        }
        for repo in repositories
    ]


def get_language_distribution(db: Session):
    """
    Returns repository counts grouped by programming language.
    """

    results = (
        db.query(
            GitHubRepository.language,
            func.count(GitHubRepository.id).label("count")
        )
        .group_by(GitHubRepository.language)
        .order_by(func.count(GitHubRepository.id).desc())
        .all()
    )

    return [
        {
            "language": language if language else "Unknown",
            "repositories": count,
        }
        for language, count in results
    ]