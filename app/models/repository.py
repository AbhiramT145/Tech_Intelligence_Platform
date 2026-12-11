from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)

    github_repo_id = Column(Integer, unique=True, nullable=False)

    repository_name = Column(String(255), nullable=False)

    owner = Column(String(255), nullable=False)

    description = Column(String(1000))

    language = Column(String(100))

    stars = Column(Integer, default=0)

    forks = Column(Integer, default=0)

    open_issues = Column(Integer, default=0)

    repository_url = Column(String(500))

    searched_keyword = Column(String(255), index=True)

    created_at = Column(DateTime(timezone=True))

    updated_at = Column(DateTime(timezone=True))

    inserted_at = Column(DateTime(timezone=True), server_default=func.now())