from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('many', views.many)
]