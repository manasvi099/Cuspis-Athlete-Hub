
from django.db import models
from accounts.models import UserProfile
from admin_panel.models import FitnessClass


class AthleteProfile(models.Model):

    FITNESS_LEVEL_CHOICES = [
        ('BEGINNER', 'Beginner'),
        ('INTERMEDIATE', 'Intermediate'),
        ('ADVANCED', 'Advanced'),
    ]

    user_profile = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='athlete_details'
    )

    height = models.FloatField(
        null=True,
        blank=True,
        help_text='Height in centimeters'
    )

    weight = models.FloatField(
        null=True,
        blank=True,
        help_text='Weight in kilograms'
    )

    fitness_goal = models.CharField(
        max_length=200,
        blank=True
    )

    fitness_level = models.CharField(
        max_length=20,
        choices=FITNESS_LEVEL_CHOICES,
        default='BEGINNER'
    )

    joined_date = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user_profile.user.username


class FitnessClassBooking(models.Model):

    athlete = models.ForeignKey(
        AthleteProfile,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    fitness_class = models.ForeignKey(
        FitnessClass,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    booking_date = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['athlete', 'fitness_class'],
                name='unique_athlete_fitness_class_booking'
            )
        ]

    def __str__(self):
        return f"{self.athlete} - {self.fitness_class}"


class FitnessRecord(models.Model):

    athlete = models.ForeignKey(
        AthleteProfile,
        on_delete=models.CASCADE,
        related_name='fitness_records'
    )

    record_date = models.DateField()

    weight = models.FloatField(
        null=True,
        blank=True
    )

    workout_name = models.CharField(
        max_length=200
    )

    duration_minutes = models.PositiveIntegerField()

    calories_burned = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    notes = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.athlete} - {self.workout_name}"
