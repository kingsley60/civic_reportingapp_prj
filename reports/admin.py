from django.contrib import admin
from .models import Report, Comment, Upvote


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "priority",
        "user",
        "created_at",
    )

    list_filter = (
        "category",
        "status",
        "priority",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "user",
        "created_at",
    )


admin.site.register(Comment)
admin.site.register(Upvote)