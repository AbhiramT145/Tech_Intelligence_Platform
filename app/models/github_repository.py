from sqlalchemy import Column, Integer, String, Float

from app.database.database import Base


class GitHubRepository(Base):
    __tablename__ = "github_repositories"

    id = Column(Integer, primary_key=True, index=True)

    github_id = Column(Integer, unique=True, nullable=False)

    name = Column(String)
    full_name = Column(String)
    owner = Column(String)

    stars = Column(Integer)
    forks = Column(Integer)

    language = Column(String)

    html_url = Column(String)

    star_fork_ratio = Column(Float)