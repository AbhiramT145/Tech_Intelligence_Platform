from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.analytics_service import (
    get_dashboard_stats,
    get_language_distribution,
    get_top_repositories,
)

router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Analytics"]
)


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    return {
        "statistics": get_dashboard_stats(db),
        "top_repositories": get_top_repositories(db),
        "languages": get_language_distribution(db),
    }