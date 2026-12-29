
from django.contrib import admin
from .models import TrainingProgram, FitnessClass


@admin.register(TrainingProgram)
class TrainingProgramAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'duration_weeks',
        'difficulty_level',
        'is_active',
        'created_at',
    )

    list_filter = (
        'difficulty_level',
        'is_active',
    )

    search_fields = (
        'title',
        'description',
    )


@admin.register(FitnessClass)
class FitnessClassAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'class_date',
        'start_time',
        'end_time',
        'capacity',
        'is_active',
    )

    list_filter = (
        'class_date',
        'is_active',
    )

    search_fields = (
        'title',
        'description',
    )
