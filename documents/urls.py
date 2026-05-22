from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="documents_home"),
    path("upload/", views.upload, name="documents_upload"),
    path("<int:pk>/analyze/", views.analyze, name="documents_analyze"),
]
