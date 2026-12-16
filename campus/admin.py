from django.contrib import admin

from .models import Department, Faculty, Location


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "hod_name")
    search_fields = ("name", "code")


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "floor", "department")
    list_filter = ("type", "department")
    search_fields = ("name",)


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "department", "office")
    list_filter = ("department",)
    search_fields = ("name",)
