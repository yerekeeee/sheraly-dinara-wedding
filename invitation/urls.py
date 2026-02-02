from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('success/', views.success, name='success'),
    path('tizim/', views.guest_list, name='guest_list'),  # Жаңа жол
]
