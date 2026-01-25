from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('many', views.many, name='many')
]