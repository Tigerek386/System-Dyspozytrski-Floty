from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("driver/", views.driver_dashboard, name="driver_dashboard"),
    path("vehicles/", views.vehicles, name="vehicles"),
    path("drivers/", views.drivers, name="drivers"),
    path("orders/", views.orders, name="orders"),
    path("map/", views.map_view, name="map"),
]