
from datetime import date, time, timedelta

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from accounts.models import UserProfile
from athlete.models import AthleteProfile
from coach.models import CoachProfile, WorkoutSchedule


class CoachModelTests(TestCase):

    def setUp(self):
        coach_user = User.objects.create_user(
            username="test_coach",
            password="TestPass123!"
        )

        coach_profile = UserProfile.objects.create(
            user=coach_user,
            role="COACH"
        )

        self.coach = CoachProfile.objects.create(
            user_profile=coach_profile,
            specialization="Strength Training",
            experience_years=5,
            is_approved=True
        )

        athlete_user = User.objects.create_user(
            username="test_athlete",
            password="TestPass123!"
        )

        athlete_profile = UserProfile.objects.create(
            user=athlete_user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=athlete_profile
        )

    def test_coach_profile_creation(self):
        self.assertEqual(
            self.coach.user_profile.user.username,
            "test_coach"
        )
        self.assertTrue(self.coach.is_approved)

    def test_coach_default_approval_status(self):
        user = User.objects.create_user(
            username="default_coach",
            password="TestPass123!"
        )

        profile = UserProfile.objects.create(
            user=user,
            role="COACH"
        )

        coach = CoachProfile.objects.create(
            user_profile=profile,
            specialization="General Fitness"
        )

        self.assertFalse(coach.is_approved)

    def test_workout_schedule_creation(self):
        schedule = WorkoutSchedule.objects.create(
            coach=self.coach,
            athlete=self.athlete,
            workout_name="Strength Training",
            description="Full body workout",
            workout_date=date.today() + timedelta(days=7),
            start_time=time(9, 0),
            end_time=time(10, 0)
        )

        self.assertEqual(schedule.workout_name, "Strength Training")
        self.assertEqual(schedule.coach, self.coach)
        self.assertEqual(schedule.athlete, self.athlete)

    def test_workout_schedule_string(self):
        schedule = WorkoutSchedule.objects.create(
            coach=self.coach,
            athlete=self.athlete,
            workout_name="Cardio Training",
            workout_date=date.today() + timedelta(days=8),
            start_time=time(10, 0),
            end_time=time(11, 0)
        )

        self.assertEqual(str(schedule), "Cardio Training")


class CoachAccessTests(TestCase):

    def setUp(self):
        coach_user = User.objects.create_user(
            username="coach_access",
            password="TestPass123!"
        )

        coach_profile = UserProfile.objects.create(
            user=coach_user,
            role="COACH"
        )

        CoachProfile.objects.create(
            user_profile=coach_profile,
            specialization="Fitness",
            is_approved=True
        )

        athlete_user = User.objects.create_user(
            username="athlete_access",
            password="TestPass123!"
        )

        athlete_profile = UserProfile.objects.create(
            user=athlete_user,
            role="ATHLETE"
        )

        AthleteProfile.objects.create(
            user_profile=athlete_profile
        )

    def test_coach_can_access_dashboard(self):
        self.client.login(
            username="coach_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("coach_dashboard")
        )

        self.assertEqual(response.status_code, 200)

    def test_athlete_cannot_access_coach_dashboard(self):
        self.client.login(
            username="athlete_access",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("coach_dashboard")
        )

        self.assertRedirects(
            response,
            reverse("home"),
            fetch_redirect_response=False
        )

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(
            reverse("coach_dashboard")
        )

        self.assertRedirects(
            response,
            reverse("login") + "?next=" + reverse("coach_dashboard"),
            fetch_redirect_response=False
        )


class CoachWorkflowTests(TestCase):

    def setUp(self):
        coach_user = User.objects.create_user(
            username="workflow_coach",
            password="TestPass123!"
        )

        coach_profile = UserProfile.objects.create(
            user=coach_user,
            role="COACH"
        )

        self.coach = CoachProfile.objects.create(
            user_profile=coach_profile,
            specialization="Fitness",
            is_approved=True
        )

        athlete_user = User.objects.create_user(
            username="workflow_athlete",
            password="TestPass123!"
        )

        athlete_profile = UserProfile.objects.create(
            user=athlete_user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=athlete_profile
        )

        self.client.login(
            username="workflow_coach",
            password="TestPass123!"
        )

    def test_coach_can_open_workout_schedule(self):
        response = self.client.get(
            reverse("workout_schedule")
        )

        self.assertEqual(response.status_code, 200)

    def test_coach_can_create_workout_schedule(self):
        response = self.client.post(
            reverse("workout_schedule"),
            {
                "athlete": self.athlete.id,
                "workout_name": "Strength Training",
                "description": "Full body workout",
                "workout_date": (
                    date.today() + timedelta(days=7)
                ).isoformat(),
                "start_time": "09:00",
                "end_time": "10:00",
            }
        )

        self.assertRedirects(
            response,
            reverse("workout_schedule"),
            fetch_redirect_response=False
        )

        self.assertTrue(
            WorkoutSchedule.objects.filter(
                coach=self.coach,
                athlete=self.athlete,
                workout_name="Strength Training"
            ).exists()
        )

    def test_coach_can_open_athlete_progress(self):
        response = self.client.get(
            reverse("athlete_progress")
        )

        self.assertEqual(response.status_code, 200)
