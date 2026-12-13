# Name: Walter Jacobo
# Assignment: CSD325 Module 11.2 - Django Basics
# Purpose: Connect the website URL to the greeting function.

from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
]