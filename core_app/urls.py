from django.urls import path
from . import views

urlpatterns = [
    path('', views.leaderboard, name='leaderboard'),
    path('teacher/<int:pk>/', views.teacher_profile, name='teacher_profile'),
]