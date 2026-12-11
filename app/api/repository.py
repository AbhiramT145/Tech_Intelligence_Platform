from fastapi import APIRouter, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi import Request
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.repository import Repository

router = APIRouter(tags=["Repository"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/repository/{repository_id}")
def repository_details(
    repository_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    repository = (
        db.query(Repository)
        .filter(
            Repository.id == repository_id
        )
        .first()
    )

    if repository is None:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    return templates.TemplateResponse(
        request=request,
        name="repository.html",
        context={
            "request": request,
            "repository": repository,
        },
    )