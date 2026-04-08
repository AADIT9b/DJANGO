from django.urls import path
from .views import current_datetime

urlpatterns = [
    path('datetime/', current_datetime),
]