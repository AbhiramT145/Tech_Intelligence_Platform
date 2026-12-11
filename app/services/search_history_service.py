from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.search_history import SearchHistory


def save_search(
    db: Session,
    keyword: str,
    results_count: int
):
    search = SearchHistory(
        keyword=keyword,
        results_count=results_count,
    )

    db.add(search)
    db.commit()
    db.refresh(search)

    return search


def get_recent_searches(
    db: Session,
    limit: int = 10
):
    searches = (
        db.query(SearchHistory)
        .order_by(SearchHistory.searched_at.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "keyword": search.keyword,
            "results_count": search.results_count,
            "searched_at": search.searched_at,
        }
        for search in searches
    ]


def get_top_keywords(
    db: Session
):
    results = (
        db.query(
            SearchHistory.keyword,
            func.count(SearchHistory.id).label("count")
        )
        .group_by(SearchHistory.keyword)
        .order_by(func.count(SearchHistory.id).desc())
        .all()
    )

    return [
        {
            "keyword": keyword,
            "count": count,
        }
        for keyword, count in results
    ]