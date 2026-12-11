from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class SearchHistory(Base):

    __tablename__ = "search_history"

    id = Column(Integer, primary_key=True, index=True)

    keyword = Column(String, nullable=False)

    results_count = Column(Integer, nullable=False)

    searched_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )