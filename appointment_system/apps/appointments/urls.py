from django.urls import path
from .views import AppointmentViews

urlpatterns = [
   path('appointments/', AppointmentViews.as_view())
]
