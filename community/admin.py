from django.contrib import admin

from .models import Announcement, Answer, Event, Question, Society


@admin.register(Society)
class SocietyAdmin(admin.ModelAdmin):
    list_display = ("name", "contact")
    search_fields = ("name",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "society", "location", "starts_at")
    list_filter = ("society",)
    search_fields = ("title",)
    date_hierarchy = "starts_at"


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "department", "author", "published_at")
    list_filter = ("department",)
    search_fields = ("title", "body")
    readonly_fields = ("author", "published_at")

    def save_model(self, request, obj, form, change):
        if not change:  # the staff member who posts it becomes the author
            obj.author = request.user
        super().save_model(request, obj, form, change)


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "created_at")
    search_fields = ("title",)
    inlines = [AnswerInline]


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ("question", "user", "is_approved")
    list_filter = ("is_approved",)
    actions = ["approve_selected"]

    @admin.action(description="Approve selected answers")
    def approve_selected(self, request, queryset):
        n = queryset.update(is_approved=True)
        self.message_user(request, f"{n} answer(s) approved.")
