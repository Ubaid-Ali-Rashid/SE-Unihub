from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    hod_name = models.CharField("Head of department", max_length=150, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.code})"


class Location(models.Model):
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, related_name="locations"
    )
    name = models.CharField(max_length=150)
    type = models.CharField(
        max_length=50, help_text="e.g. building, office, lab, library, cafeteria"
    )
    floor = models.CharField(max_length=20, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    directions = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Faculty(models.Model):
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, related_name="faculty"
    )
    office = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="faculty",
    )
    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "faculty"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - {self.designation}"
