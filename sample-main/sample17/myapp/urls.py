from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path('delete/<int:id>/', views.delete_item, name='delete_item'),
]