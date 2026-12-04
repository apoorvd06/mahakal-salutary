from django.urls import path
from . import views

urlpatterns = [
    path('', views.skill_development, name='skill_development'),
]