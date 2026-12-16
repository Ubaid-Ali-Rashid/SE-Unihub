from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import ChecklistItem, User, UserChecklist


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("UniHub", {"fields": ("department", "role", "batch_year")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("UniHub", {"fields": ("department", "role", "batch_year")}),
    )
    list_display = ("username", "email", "role", "department", "batch_year")
    list_filter = ("role", "department")


@admin.register(ChecklistItem)
class ChecklistItemAdmin(admin.ModelAdmin):
    list_display = ("title", "list_type", "sort_order")
    list_filter = ("list_type",)


@admin.register(UserChecklist)
class UserChecklistAdmin(admin.ModelAdmin):
    list_display = ("user", "item", "is_done")
    list_filter = ("is_done",)
