from django.urls import path
from . import views

urlpatterns = [
    path('inicio/', views.inicio, name='inicio_productos'),
    path('data/', views.data, name='data_productos'),
    path('api/', views.api_productos, name='api_productos'),
]