from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('update/<int:id>/', views.update_student, name='update_student'),
]