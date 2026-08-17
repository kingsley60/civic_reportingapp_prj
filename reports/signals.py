from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from .models import Report, Notification


@receiver(pre_save, sender=Report)
def capture_old_status(sender, instance, **kwargs):
    """
    Capture the report's previous status before it is saved.
    """

    if not instance.pk:
        instance._old_status = None
        return

    try:
        old_report = Report.objects.get(pk=instance.pk)
        instance._old_status = old_report.status
    except Report.DoesNotExist:
        instance._old_status = None


@receiver(post_save, sender=Report)
def create_status_notification(sender, instance, created, **kwargs):
    """
    Create a notification when an existing report's status changes.
    """

    # Don't create a status notification when the report is first created.
    if created:
        return

    old_status = getattr(instance, "_old_status", None)

    # Status did not change.
    if old_status == instance.status:
        return

    # Get the human-readable status name.
    status_display = instance.get_status_display()

    Notification.objects.create(
        user=instance.user,
        report=instance,
        notification_type="status",
        message=f"Your report status has been updated to {status_display}."
    )