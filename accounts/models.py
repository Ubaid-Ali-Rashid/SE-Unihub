from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """ERD: USER. Extends Django's user (gives name, email, password, login)."""

    ROLE_CHOICES = [
        ("student", "Student"),
        ("staff", "Staff"),
        ("admin", "Admin"),
    ]

    department = models.ForeignKey(
        "campus.Department",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")
    batch_year = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.get_full_name() or self.username


class ChecklistItem(models.Model):
    """ERD: CHECKLIST_ITEM - a task template, e.g. 'Submit fee voucher'."""

    list_type = models.CharField(
        max_length=50, help_text="e.g. admission, hostel, first-week"
    )
    title = models.CharField(max_length=200)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["list_type", "sort_order"]

    def __str__(self):
        return f"[{self.list_type}] {self.title}"


class UserChecklist(models.Model):
    """ERD: USER_CHECKLIST - which items each user has ticked."""

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="checklist"
    )
    item = models.ForeignKey(ChecklistItem, on_delete=models.CASCADE)
    is_done = models.BooleanField(default=False)

    class Meta:
        unique_together = ("user", "item")

    def __str__(self):
        return f"{self.user} - {self.item} ({'done' if self.is_done else 'pending'})"
