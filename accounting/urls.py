from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="accounting_home"),
    path("accounts/new/", views.account_create, name="accounting_account_create"),
    path("accounts/<int:pk>/", views.account_detail, name="accounting_account_detail"),
    path("entries/new/", views.entry_create, name="accounting_entry_create"),
]
