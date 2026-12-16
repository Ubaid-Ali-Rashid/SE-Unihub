from django.urls import path
from . import views

urlpatterns = [
    path("societies/", views.societies_events, name="societies_events"),
    path("qa/", views.qa_list, name="qa_list"),
    path("qa/<int:pk>/", views.qa_detail, name="qa_detail"),
]