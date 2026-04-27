from django.urls import path
from .views import DoctorsView

urlpatterns = [
    path('doctors/', DoctorsView.as_view())
]
