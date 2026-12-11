from sqlalchemy.orm import Session

from app.models.repository import Repository


def save_repositories(db: Session, repositories: list):

    saved_repositories = []

    for repo in repositories:

        existing_repo = (
            db.query(Repository)
            .filter(
                Repository.github_repo_id == repo["github_repo_id"]
            )
            .first()
        )

        if existing_repo:
            saved_repositories.append(existing_repo)
            continue

        new_repo = Repository(**repo)

        db.add(new_repo)

        saved_repositories.append(new_repo)

    db.commit()

    for repo in saved_repositories:
        db.refresh(repo)

    return saved_repositories