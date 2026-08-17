from django.urls import path
from . import views

app_name = "reports"

urlpatterns = [
    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "create/",
        views.create_report,
        name="create_report"
    ),

    path(
        "get-lgas/",
        views.get_lgas,
        name="get_lgas"
    ),

    path(
        "my_reports/",
        views.my_reports,
        name="my_reports"
    ),

    path(
        "all_reports/",
        views.all_reports,
        name="all_reports"
    ),

    path(
        "report/<int:pk>/",
        views.report_detail,
        name="report_detail"
    ),

     path(
        "report/<int:pk>/edit/",
        views.edit_report,
        name="edit_report"
    ),

    path(
        "report/<int:pk>/delete/",
        views.delete_report,
        name="delete_report"
    ),

    path(
    "report/<int:pk>/comment/",
    views.add_comment,
    name="add_comment"
    ),

    path(
        "report/<int:pk>/upvote/",
        views.upvote_report,
        name="upvote_report"
    ),

    path(
    "notifications/",
    views.notifications,
    name="notifications"
    ),

    path(
    "notifications/<int:pk>/read/",
    views.mark_notification_read,
    name="mark_notification_read"
    ),

    path(
    "notifications/read-all/",
    views.mark_all_notifications_read,
    name="mark_all_notifications_read"
    ),
]