from django.contrib import admin

from .models import FAQ, Category, Course, Deadline, Guideline


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "kind")
    list_filter = ("kind",)
    search_fields = ("name",)


@admin.register(Guideline)
class GuidelineAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "department", "last_updated")
    list_filter = ("category", "department")
    search_fields = ("title", "body")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "department", "semester")
    list_filter = ("department", "semester")
    search_fields = ("code", "title")


@admin.register(Deadline)
class DeadlineAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "department", "due_date")
    list_filter = ("category", "department")
    search_fields = ("title",)
    date_hierarchy = "due_date"


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "category", "last_updated")
    list_filter = ("category",)
    search_fields = ("question", "answer")
