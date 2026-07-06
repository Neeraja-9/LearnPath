from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),

    path("python/", views.python_course, name="python"),
    path("html/", views.html_course, name="html"),
    path("javascript/", views.javascript_course, name="javascript"),
    path("django/", views.django_course, name="django"),
    path("<str:course>/<str:topic>/", views.topic, name="topic"),
]