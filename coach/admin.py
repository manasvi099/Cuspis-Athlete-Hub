
from django.contrib import admin
from .models import CoachProfile, WorkoutSchedule


@admin.register(CoachProfile)
class CoachProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user_profile',
        'specialization',
        'experience_years',
        'is_approved',
    )

    list_filter = ('is_approved', 'specialization')

    list_editable = ('is_approved',)


@admin.register(WorkoutSchedule)
class WorkoutScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'workout_name',
        'coach',
        'athlete',
        'workout_date',
    )
