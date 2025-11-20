
from django.urls import path
from .views import *
urlpatterns = [
    path('', home, name='home'),
    path('camera/', camera_view, name='camera'),
    path('video_feed/', video_feed, name='video_feed'),
]
