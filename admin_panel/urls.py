
from django.urls import path
from . import views


urlpatterns = [
    path(
        'training-programs/',
        views.public_training_programs_view,
        name='public_training_programs'
    ),

    path(
        'training-programs/<int:program_id>/',
        views.public_training_program_detail_view,
        name='public_training_program_detail'
    ),

    path(
        'fitness-classes/',
        views.public_fitness_classes_view,
        name='public_fitness_classes'
    ),
]
