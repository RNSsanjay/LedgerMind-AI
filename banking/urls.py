from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="banking_home"),
    path("accounts/new/", views.account_create, name="banking_account_create"),
    path("transactions/new/", views.transaction_create, name="banking_transaction_create"),
]
