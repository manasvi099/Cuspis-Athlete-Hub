
from django.shortcuts import render, get_object_or_404

from .models import TrainingProgram, FitnessClass


def public_training_programs_view(request):

    programs = TrainingProgram.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(
        request,
        'public_training_programs.html',
        {'programs': programs}
    )


def public_training_program_detail_view(request, program_id):

    program = get_object_or_404(
        TrainingProgram,
        id=program_id,
        is_active=True
    )

    return render(
        request,
        'public_training_program_detail.html',
        {'program': program}
    )


def public_fitness_classes_view(request):

    classes = FitnessClass.objects.filter(
        is_active=True
    ).order_by('class_date', 'start_time')

    return render(
        request,
        'public_fitness_classes.html',
        {'classes': classes}
    )
