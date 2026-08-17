
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse

from .forms import ReportForm, CommentForm
from .models import Report,Upvote, LGA
from .models import Notification


def home(request):

    latest_reports = Report.objects.select_related(
        "user",
        "state",
        "lga"
    ).order_by("-created_at")[:5]

    context = {
        "latest_reports": latest_reports,
    }

    return render(
        request,
        "reports/home.html",
        context
    )


@login_required
def dashboard(request):
    reports = Report.objects.filter(
        user=request.user
    ).order_by("-created_at")

    context = {
        "reports": reports,
        "report_count": reports.count(),

        "pending_count": reports.filter(
            status="pending"
        ).count(),

        "review_count": reports.filter(
            status="review"
        ).count(),

        "progress_count": reports.filter(
            status="progress"
        ).count(),

        "resolved_count": reports.filter(
            status="resolved"
        ).count(),
    }

    return render(
        request,
        "reports/dashboard.html",
        context
    )

@login_required
def create_report(request):
    if request.method == "POST":
        form = ReportForm(request.POST,request.FILES)

        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()

            return redirect("reports:my_reports")

    else:
        form = ReportForm()

    return render(request, "create_report.html",{'form':form})

@login_required
def get_lgas(request):

    state_id = request.GET.get("state_id")

    if not state_id:
        return JsonResponse(
            {
                "lgas": []
            }
        )

    lgas = LGA.objects.filter(
        state_id=state_id
    ).order_by("name")

    data = [
        {
            "id": lga.id,
            "name": lga.name,
        }
        for lga in lgas
    ]

    return JsonResponse(
        {
            "lgas": data
        }
    )

@login_required
def edit_report(request, pk):

    report = get_object_or_404(
        Report,
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        form = ReportForm(
            request.POST,
            request.FILES,
            instance=report
        )

        if form.is_valid():
            form.save()

            return redirect(
                "reports:report_detail",
                pk=report.pk
            )

    else:
        form = ReportForm(instance=report)

    return render(
        request,
        "reports/edit_report.html",
        {
            "form": form,
            "report": report,
        }
    )


@login_required
@require_POST
def delete_report(request, pk):

    report = get_object_or_404(
        Report,
        pk=pk,
        user=request.user
    )

    report.delete()

    return redirect("reports:my_reports")


@login_required
def my_reports(request):

    reports = Report.objects.filter(
        user=request.user
    ).order_by("-created_at")

    # Search
    search = request.GET.get("search", "").strip()

    if search:
        reports = reports.filter(
            title__icontains=search
        )

    # Category
    selected_category = request.GET.get("category", "")

    if selected_category:
        reports = reports.filter(
            category=selected_category
        )

    # Status
    selected_status = request.GET.get("status", "")

    if selected_status:
        reports = reports.filter(
            status=selected_status
        )

    # Priority
    selected_priority = request.GET.get("priority", "")

    if selected_priority:
        reports = reports.filter(
            priority=selected_priority
        )

    # Date range
    from_date = request.GET.get("from_date", "")

    if from_date:
        reports = reports.filter(
            created_at__date__gte=from_date
        )

    to_date = request.GET.get("to_date", "")

    if to_date:
        reports = reports.filter(
            created_at__date__lte=to_date
        )

    # Pagination
    paginator = Paginator(reports, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    has_filters = any([
        search,
        selected_category,
        selected_status,
        selected_priority,
        from_date,
        to_date,
    ])

    context = {
        "reports": page_obj,

        "page_obj": page_obj,

        "search": search,

        "selected_category": selected_category,
        "selected_status": selected_status,
        "selected_priority": selected_priority,

        "from_date": from_date,
        "to_date": to_date,

        "has_filters": has_filters,

        "category_choices": Report.CATEGORY_CHOICES,
        "status_choices": Report.STATUS_CHOICES,
        "priority_choices": Report.PRIORITY_CHOICES,
    }

    return render(
        request,
        "reports/my_reports.html",
        context
    )

@login_required
def report_detail(request, pk):

    report = get_object_or_404(
        Report,
        pk=pk
    )

    comments = report.comments.all().order_by("-created_at")

    comment_form = CommentForm()

    context = {
        "report": report,
        "comments": comments,
        "comment_form": comment_form,
    }

    return render(
        request,
        "reports/report_detail.html",
        context
    )

@login_required
@require_POST
def add_comment(request, pk):

    report = get_object_or_404(
        Report,
        pk=pk
    )

    comment_form = CommentForm(request.POST)

    if comment_form.is_valid():

        comment = comment_form.save(commit=False)

        comment.report = report
        comment.user = request.user

        comment.save()

    return redirect(
        "reports:report_detail",
        pk=report.pk
    )

@login_required
@require_POST
def upvote_report(request, pk):

    report = get_object_or_404(
        Report,
        pk=pk
    )

    Upvote.objects.get_or_create(
        report=report,
        user=request.user
    )

    return redirect(
        "reports:report_detail",
        pk=report.pk
    )

@login_required
def all_reports(request):

    reports = Report.objects.all().order_by("-created_at")

    context = {
        "reports": reports
    }

    return render(
        request,
        "reports/all_reports.html",
        context
    )

@login_required
def notifications(request):
    user_notifications = Notification.objects.filter(
        user=request.user
    ).select_related("report")

    return render(
        request,
        "reports/notifications.html",
        {
            "notifications": user_notifications,
        }
    )

@login_required
def mark_notification_read(request, pk):
    notification = get_object_or_404(
        Notification,
        pk=pk,
        user=request.user
    )

    notification.is_read = True
    notification.save(update_fields=["is_read"])

    return redirect("reports:notifications")


@login_required
def mark_all_notifications_read(request):
    Notification.objects.filter(
        user=request.user,
        is_read=False
    ).update(is_read=True)

    return redirect("reports:notifications")