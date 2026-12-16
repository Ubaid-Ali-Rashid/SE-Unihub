from django.conf import settings
from django.db import models


class Society(models.Model):
    """ERD: SOCIETY - a student society or club."""

    name = models.CharField(max_length=150)
    how_to_join = models.TextField(blank=True)
    contact = models.CharField(max_length=150, blank=True)

    class Meta:
        verbose_name_plural = "societies"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Event(models.Model):
    """ERD: EVENT - something a society organises, at a campus location."""

    society = models.ForeignKey(
        Society, on_delete=models.CASCADE, related_name="events"
    )
    location = models.ForeignKey(
        "campus.Location",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="events",
    )
    title = models.CharField(max_length=200)
    starts_at = models.DateTimeField()

    class Meta:
        ordering = ["starts_at"]

    def __str__(self):
        return f"{self.title} ({self.starts_at:%d %b %Y})"


class Announcement(models.Model):
    """ERD: ANNOUNCEMENT - news from staff, for everyone or one department."""

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="announcements",
    )
    department = models.ForeignKey(
        "campus.Department",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="announcements",
        help_text="Leave empty to show to everyone.",
    )
    title = models.CharField(max_length=200)
    body = models.TextField(blank=True)  # added so an announcement can say something
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title


class Question(models.Model):
    """ERD: QUESTION - a fresher asks the community."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="questions"
    )
    title = models.CharField(max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Answer(models.Model):
    """ERD: ANSWER - a reply to a question. Staff approve it before it shows."""

    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, related_name="answers"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="answers"
    )
    body = models.TextField()
    is_approved = models.BooleanField(default=False)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"Answer to: {self.question}"
