
from django.urls import path
from . import views

urlpatterns = [

    path(
        'dashboard/',
        views.athlete_dashboard,
        name='athlete_dashboard'
    ),

    path(
        'training-programs/',
        views.training_programs_view,
        name='training_programs'
    ),

    path(
        'fitness-classes/',
        views.fitness_classes_view,
        name='fitness_classes'
    ),

    path(
        'fitness-records/',
        views.fitness_records_view,
        name='fitness_records'
    ),

    path(
        'my-workout-schedules/',
        views.my_workout_schedules_view,
        name='my_workout_schedules'
    ),

]
