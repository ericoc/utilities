from django.urls import path

from .views import ElectricView, ElectricHoursView


urlpatterns = [
    path("", ElectricView.as_view(), name="electric"),
    path("hours/", ElectricHoursView.as_view(), name="electric_hours"),
]
