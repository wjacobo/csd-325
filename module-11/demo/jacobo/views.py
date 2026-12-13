# Name: Walter Jacobo
# Assignment: CSD325 Module 11.2 - Django Basics
# Purpose: Display a simple greeting using Django.

from django.http import HttpResponse


def home(request):
    """Display a greeting on the webpage."""
    return HttpResponse("Jacobo says Hello!")