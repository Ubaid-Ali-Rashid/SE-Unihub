from django.contrib import admin
from django.urls import include, path
from django.utils import timezone
from django.views.generic import TemplateView

from guides.models import Deadline
from community.models import Announcement, Event


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        now = timezone.now()
        ctx["next_deadlines"] = Deadline.objects.filter(due_date__gte=now)[:3]
        ctx["latest_announcements"] = Announcement.objects.all()[:2]
        ctx["next_events"] = Event.objects.filter(starts_at__gte=now)[:2]
        return ctx


urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("guides.urls")),
    path("", include("community.urls")),
    path("", HomeView.as_view(), name="home"),
]