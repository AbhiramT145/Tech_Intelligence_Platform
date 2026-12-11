from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.analytics_service import (
    get_dashboard_stats,
    get_top_repositories,
    get_language_distribution,
)
from app.services.search_history_service import (
    get_recent_searches,
    get_top_keywords,
)

router = APIRouter(tags=["Dashboard"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def dashboard(
    request: Request,
    db: Session = Depends(get_db)
):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "stats": get_dashboard_stats(db),
            "repositories": get_top_repositories(db),
            "languages": get_language_distribution(db),
            "recent_searches": get_recent_searches(db),
            "top_keywords": get_top_keywords(db),
        },
    )