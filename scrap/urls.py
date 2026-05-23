from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="scrap_home"),
    path("grades/new/", views.grade_create, name="scrap_grade_create"),
    path("deals/new/", views.deal_create, name="scrap_deal_create"),
]
