from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.github_service import search_github_repositories
from app.services.repository_service import save_repositories
from app.utils.github_transformer import transform_repositories

router = APIRouter(
    prefix="/api/v1/search",
    tags=["Search"]
)


@router.get("/repositories")
def search_repositories(
    query: str,
    db: Session = Depends(get_db)
):

    try:

        github_data = search_github_repositories(query)

        repositories = transform_repositories(
            github_data,
            query
        )

        saved_repositories = save_repositories(
            db,
            repositories
        )

        return {
            "message": "Repositories fetched successfully.",
            "count": len(saved_repositories),
            "repositories": saved_repositories
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )