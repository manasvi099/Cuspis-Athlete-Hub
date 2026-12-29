
from django.db import models
from accounts.models import UserProfile
from athlete.models import AthleteProfile


class CoachProfile(models.Model):

    user_profile = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='coach_details'
    )

    specialization = models.CharField(max_length=150)
    experience_years = models.PositiveIntegerField(default=0)
    qualification = models.CharField(max_length=200, blank=True)
    certification = models.CharField(max_length=200, blank=True)
    bio = models.TextField(blank=True)

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_profile.user.username


class WorkoutSchedule(models.Model):

    coach = models.ForeignKey(
        CoachProfile,
        on_delete=models.CASCADE,
        related_name='workout_schedules'
    )

    athlete = models.ForeignKey(
        AthleteProfile,
        on_delete=models.CASCADE,
        related_name='workout_schedules'
    )

    workout_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    workout_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.workout_name
