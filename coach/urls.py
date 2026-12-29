
from django.urls import path
from . import views

urlpatterns = [

    path(
        'dashboard/',
        views.coach_dashboard,
        name='coach_dashboard'
    ),

    path(
        'workout-schedule/',
        views.workout_schedule_view,
        name='workout_schedule'
    ),

    path(
        'athlete-progress/',
        views.athlete_progress_view,
        name='athlete_progress'
    ),

]
