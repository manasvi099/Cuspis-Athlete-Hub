
from datetime import date, time, timedelta

from django.test import TestCase
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.urls import reverse

from accounts.models import UserProfile
from athlete.models import (
    AthleteProfile,
    FitnessClassBooking,
    FitnessRecord,
)
from admin_panel.models import FitnessClass


class AthleteModelTests(TestCase):

    def setUp(self):
        user = User.objects.create_user(
            username="test_athlete",
            password="TestPass123!"
        )

        profile = UserProfile.objects.create(
            user=user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=profile,
            height=175,
            weight=70,
            fitness_goal="Build strength",
            fitness_level="INTERMEDIATE"
        )

        self.fitness_class = FitnessClass.objects.create(
            title="Yoga",
            description="Yoga fitness session",
            class_date=date.today() + timedelta(days=14),
            start_time=time(9, 0),
            end_time=time(10, 0),
            capacity=20,
            is_active=True
        )

    def test_athlete_profile_creation(self):
        self.assertEqual(
            self.athlete.user_profile.user.username,
            "test_athlete"
        )
        self.assertEqual(self.athlete.fitness_level, "INTERMEDIATE")

    def test_fitness_class_booking_creation(self):
        booking = FitnessClassBooking.objects.create(
            athlete=self.athlete,
            fitness_class=self.fitness_class
        )

        self.assertEqual(booking.athlete, self.athlete)
        self.assertEqual(booking.fitness_class, self.fitness_class)

    def test_duplicate_booking_is_rejected(self):
        FitnessClassBooking.objects.create(
            athlete=self.athlete,
            fitness_class=self.fitness_class
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                FitnessClassBooking.objects.create(
                    athlete=self.athlete,
                    fitness_class=self.fitness_class
                )

    def test_fitness_record_creation(self):
        record = FitnessRecord.objects.create(
            athlete=self.athlete,
            record_date=date.today(),
            weight=70,
            workout_name="Cardio",
            duration_minutes=30,
            calories_burned=250,
            notes="Good workout"
        )

        self.assertEqual(record.workout_name, "Cardio")
        self.assertEqual(record.duration_minutes, 30)


class AthleteAccessTests(TestCase):

    def setUp(self):
        self.athlete_user = User.objects.create_user(
            username="athlete_access",
            password="TestPass123!"
        )

        athlete_profile = UserProfile.objects.create(
            user=self.athlete_user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=athlete_profile
        )

        self.coach_user = User.objects.create_user(
            username="coach_access",
            password="TestPass123!"
        )

        UserProfile.objects.create(
            user=self.coach_user,
            role="COACH"
        )

    def test_athlete_can_access_dashboard(self):
        self.client.login(
            username="athlete_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("athlete_dashboard")
        )

        self.assertEqual(response.status_code, 200)

    def test_coach_cannot_access_athlete_dashboard(self):
        self.client.login(
            username="coach_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("athlete_dashboard")
        )

        self.assertRedirects(
            response,
            reverse("home"),
            fetch_redirect_response=False
        )

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(
            reverse("athlete_dashboard")
        )

        self.assertRedirects(
            response,
            reverse("login") + "?next=" + reverse("athlete_dashboard"),
            fetch_redirect_response=False
        )

    def test_athlete_can_access_training_programs(self):
        self.client.login(
            username="athlete_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("training_programs")
        )

        self.assertEqual(response.status_code, 200)

    def test_coach_cannot_access_training_programs(self):
        self.client.login(
            username="coach_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("training_programs")
        )

        self.assertRedirects(
            response,
            reverse("home"),
            fetch_redirect_response=False
        )


class AthleteWorkflowTests(TestCase):

    def setUp(self):
        user = User.objects.create_user(
            username="workflow_athlete",
            password="TestPass123!"
        )

        profile = UserProfile.objects.create(
            user=user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=profile
        )

        self.fitness_class = FitnessClass.objects.create(
            title="Morning Yoga",
            description="Morning yoga session",
            class_date=date.today() + timedelta(days=14),
            start_time=time(9, 0),
            end_time=time(10, 0),
            capacity=10,
            is_active=True
        )

        self.client.login(
            username="workflow_athlete",
            password="TestPass123!"
        )

    def test_athlete_can_book_fitness_class(self):
        response = self.client.post(
            reverse("fitness_classes"),
            {"class_id": self.fitness_class.id}
        )

        self.assertRedirects(
            response,
            reverse("fitness_classes"),
            fetch_redirect_response=False
        )

        self.assertTrue(
            FitnessClassBooking.objects.filter(
                athlete=self.athlete,
                fitness_class=self.fitness_class
            ).exists()
        )

    def test_duplicate_fitness_class_booking_is_prevented(self):
        FitnessClassBooking.objects.create(
            athlete=self.athlete,
            fitness_class=self.fitness_class
        )

        self.client.post(
            reverse("fitness_classes"),
            {"class_id": self.fitness_class.id}
        )

        self.assertEqual(
            FitnessClassBooking.objects.filter(
                athlete=self.athlete,
                fitness_class=self.fitness_class
            ).count(),
            1
        )

    def test_invalid_fitness_record_is_rejected(self):
        response = self.client.post(
            reverse("fitness_records"),
            {
                "record_date": date.today().isoformat(),
                "workout_name": "Cardio",
                "duration_minutes": "-10",
                "weight": "70",
                "calories_burned": "200",
                "notes": "Test"
            }
        )

        self.assertRedirects(
            response,
            reverse("fitness_records"),
            fetch_redirect_response=False
        )

        self.assertEqual(
            FitnessRecord.objects.filter(
                athlete=self.athlete
            ).count(),
            0
        )
