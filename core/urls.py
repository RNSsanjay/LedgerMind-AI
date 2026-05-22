from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.LedgerLoginView.as_view(), name="login"),
    path("logout/", views.LedgerLogoutView.as_view(), name="logout"),
    path("register/", views.register, name="register"),
]
