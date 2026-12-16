from django.db import models


class Category(models.Model):
    """ERD: CATEGORY - groups guidelines, deadlines and FAQs (e.g. Admission, Hostel)."""

    name = models.CharField(max_length=100)
    kind = models.CharField(
        max_length=50,
        help_text="What it groups, e.g. guideline, deadline, faq",
    )

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["kind", "name"]

    def __str__(self):
        return f"{self.name} ({self.kind})"


class Guideline(models.Model):
    """ERD: GUIDELINE - a campus rule or fresher guideline."""

    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="guidelines"
    )
    department = models.ForeignKey(
        "campus.Department",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="guidelines",
        help_text="Leave empty for a rule that applies to the whole university.",
    )
    title = models.CharField(max_length=200)
    body = models.TextField()
    last_updated = models.DateField(auto_now=True)

    class Meta:
        ordering = ["category", "title"]

    def __str__(self):
        return self.title


class Course(models.Model):
    """ERD: COURSE - a subject offered by a department."""

    department = models.ForeignKey(
        "campus.Department", on_delete=models.CASCADE, related_name="courses"
    )
    code = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    semester = models.PositiveSmallIntegerField(help_text="1 to 8")

    class Meta:
        ordering = ["department", "semester", "code"]
        unique_together = ("department", "code")

    def __str__(self):
        return f"{self.code} - {self.title}"


class Deadline(models.Model):
    """ERD: DEADLINE - admissions, fees, registration dates."""

    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="deadlines"
    )
    department = models.ForeignKey(
        "campus.Department",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="deadlines",
        help_text="Leave empty for a deadline that applies to everyone.",
    )
    title = models.CharField(max_length=200)
    due_date = models.DateTimeField()

    class Meta:
        ordering = ["due_date"]

    def __str__(self):
        return f"{self.title} ({self.due_date:%d %b %Y})"


class FAQ(models.Model):
    """ERD: FAQ - frequently asked question with an official answer."""

    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="faqs"
    )
    question = models.CharField(max_length=300)
    answer = models.TextField()
    last_updated = models.DateField(auto_now=True)

    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        ordering = ["category", "question"]

    def __str__(self):
        return self.question
