from django.urls import path
from .views import get_logs, get_log_by_id, get_log_stats

urlpatterns = [
    path("apis/", get_logs),
    path("apis/stats/", get_log_stats),
    path("apis/<int:log_id>/", get_log_by_id),
]
