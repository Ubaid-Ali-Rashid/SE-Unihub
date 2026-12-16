from django.urls import path
from . import views

urlpatterns = [
    path("guidelines/", views.guidelines_list, name="guidelines_list"),
    path("deadlines/", views.deadlines_calendar, name="deadlines_calendar"),
    path("faq/", views.faq_list, name="faq_list"),
]
