
from django.contrib import admin
from .models import AthleteProfile, FitnessClassBooking, FitnessRecord


@admin.register(AthleteProfile)
class AthleteProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user_profile',
        'height',
        'weight',
        'fitness_level',
        'joined_date',
    )

    list_filter = (
        'fitness_level',
    )


@admin.register(FitnessClassBooking)
class FitnessClassBookingAdmin(admin.ModelAdmin):

    list_display = (
        'athlete',
        'fitness_class',
        'booking_date',
    )

    list_filter = (
        'booking_date',
    )

    search_fields = (
        'athlete__user_profile__user__username',
        'fitness_class__title',
    )


@admin.register(FitnessRecord)
class FitnessRecordAdmin(admin.ModelAdmin):

    list_display = (
        'athlete',
        'record_date',
        'workout_name',
        'duration_minutes',
        'calories_burned',
        'weight',
    )

    list_filter = (
        'record_date',
    )

    search_fields = (
        'workout_name',
        'athlete__user_profile__user__username',
    )
