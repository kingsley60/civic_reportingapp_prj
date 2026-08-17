from django.db import models
from django.conf import settings


# =========================================================
# STATE
# =========================================================

class State(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


# =========================================================
# LGA
# =========================================================

class LGA(models.Model):

    state = models.ForeignKey(
        State,
        on_delete=models.CASCADE,
        related_name="lgas"
    )

    name = models.CharField(
        max_length=100
    )

    class Meta:
        unique_together = ("state", "name")
        ordering = ["name"]

    def __str__(self):
        return self.name


# =========================================================
# REPORT
# =========================================================

class Report(models.Model):

    CATEGORY_CHOICES = [
        ("road", "Road Damage"),
        ("waste", "Waste Management"),
        ("water", "Water Supply"),
        ("electricity", "Electricity"),
        ("drainage", "Drainage"),
        ("security", "Security"),
        ("domestic violence", "Domestic Violence"),
        ("election malpractice", "Election Malpractice"),
        ("disease outbreak", "Disease Outbreak"),
        ("vandalism", "Vandalism"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("review", "Under Review"),
        ("progress", "In Progress"),
        ("resolved", "Resolved"),
    ]

    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
        ("critical", "Critical"),
    ]

    # =====================================================
    # USER
    # =====================================================

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    # =====================================================
    # REPORT INFORMATION
    # =====================================================

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    image = models.ImageField(
        upload_to="reports/",
        blank=True,
        null=True
    )

    # =====================================================
    # LOCATION
    # =====================================================

    latitude = models.FloatField()

    longitude = models.FloatField()

    state = models.ForeignKey(
        State,
        on_delete=models.PROTECT,
        related_name="reports"
    )

    lga = models.ForeignKey(
        LGA,
        on_delete=models.PROTECT,
        related_name="reports"
    )

    location_name = models.CharField(
        max_length=255,
        blank=True
    )

    # =====================================================
    # PRIORITY AND STATUS
    # =====================================================

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="medium"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    # =====================================================
    # TIMESTAMPS
    # =====================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title


# =========================================================
# COMMENT
# =========================================================

class Comment(models.Model):

    report = models.ForeignKey(
        Report,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.report.title}"


# =========================================================
# UPVOTE
# =========================================================

class Upvote(models.Model):

    report = models.ForeignKey(
        Report,
        on_delete=models.CASCADE,
        related_name="upvotes"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="upvotes"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ("report", "user")

    def __str__(self):
        return f"{self.user.username} upvoted {self.report.title}"


# =========================================================
# NOTIFICATION
# =========================================================

class Notification(models.Model):

    NOTIFICATION_TYPES = [
        ("status", "Status Update"),
        ("comment", "New Comment"),
        ("upvote", "New Upvote"),
        ("system", "System Message"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    report = models.ForeignKey(
        "Report",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notifications"
    )

    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES,
        default="system"
    )

    message = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.message[:50]}"