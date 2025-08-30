from django.urls import path
from .views import *

urlpatterns = [
    path("ping-public/", ping_public),
    path("ping-private/", ping_private),
]