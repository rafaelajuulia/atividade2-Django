from django.urls import path
from . import views

urlpatterns = [
    path('', views.paginaBarbearia, name='barbearia'),
]