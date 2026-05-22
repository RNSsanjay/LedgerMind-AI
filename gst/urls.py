from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="gst_home"),
    path("invoices/new/", views.invoice_create, name="gst_invoice_create"),
]
