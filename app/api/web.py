from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.github_service import search_github_repositories
from app.services.repository_service import save_repositories
from app.services.search_history_service import save_search
from app.utils.github_transformer import transform_repositories

router = APIRouter(tags=["Web"])


@router.get("/search")
def search(
    query: str,
    db: Session = Depends(get_db)
):
    # Fetch repositories from GitHub
    github_data = search_github_repositories(query)

    # Transform API response into Repository objects
    repositories = transform_repositories(
        github_data,
        query
    )

    # Save repositories to PostgreSQL
    save_repositories(
        db,
        repositories
    )

    # Save search history
    save_search(
        db=db,
        keyword=query,
        results_count=len(repositories)
    )

    # Redirect back to dashboard
    return RedirectResponse(
        url="/",
        status_code=303
    )