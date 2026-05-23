from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="inventory_home"),
    path("products/new/", views.product_create, name="inventory_product_create"),
    path("movements/new/", views.movement_create, name="inventory_movement_create"),
]
