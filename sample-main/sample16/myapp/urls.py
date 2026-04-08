from django.urls import path
from . import views

urlpatterns = [
    path('passed/', views.passed_students, name='passed_students'),
]