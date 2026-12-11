from app.services.analytics_service import get_dashboard_stats


def test_dashboard_function_exists():
    assert callable(get_dashboard_stats)