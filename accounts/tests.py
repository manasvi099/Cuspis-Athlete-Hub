
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from accounts.models import UserProfile
from accounts.forms import UserRegistrationForm
from athlete.models import AthleteProfile
from coach.models import CoachProfile


class AccountViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="athlete_test",
            password="TestPass123!"
        )

        UserProfile.objects.create(
            user=self.user,
            role="ATHLETE"
        )

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)

    def test_valid_athlete_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "athlete_test",
                "password": "TestPass123!"
            }
        )

        self.assertRedirects(
            response,
            reverse("athlete_dashboard"),
            fetch_redirect_response=False
        )

    def test_invalid_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "athlete_test",
                "password": "WrongPassword"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Invalid username or password."
        )

    def test_logout(self):
        self.client.login(
            username="athlete_test",
            password="TestPass123!"
        )

        response = self.client.post(reverse("logout"))

        self.assertRedirects(
            response,
            reverse("login"),
            fetch_redirect_response=False
        )

        self.assertNotIn(
            "_auth_user_id",
            self.client.session
        )

    def test_registration_page_loads(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)


class RegistrationFormTests(TestCase):

    def valid_registration_data(self):
        return {
            "username": "new_athlete",
            "first_name": "Test",
            "last_name": "Athlete",
            "email": "athlete@example.com",
            "role": "ATHLETE",
            "phone": "9876543210",
            "date_of_birth": "2002-05-15",
            "gender": "MALE",
            "address": "Surat, Gujarat",
            "password1": "StrongTestPass123!",
            "password2": "StrongTestPass123!",
        }

    def test_valid_registration_form(self):
        form = UserRegistrationForm(
            data=self.valid_registration_data()
        )

        self.assertTrue(form.is_valid(), form.errors)

    def test_password_mismatch_is_rejected(self):
        data = self.valid_registration_data()
        data["password2"] = "DifferentPass123!"

        form = UserRegistrationForm(data=data)

        self.assertFalse(form.is_valid())

    def test_invalid_email_is_rejected(self):
        data = self.valid_registration_data()
        data["email"] = "invalid-email"

        form = UserRegistrationForm(data=data)

        self.assertFalse(form.is_valid())

    def test_invalid_role_is_rejected(self):
        data = self.valid_registration_data()
        data["role"] = "INVALID"

        form = UserRegistrationForm(data=data)

        self.assertFalse(form.is_valid())


class RegistrationWorkflowTests(TestCase):

    def test_athlete_registration_creates_profiles(self):
        data = RegistrationFormTests().valid_registration_data()

        response = self.client.post(
            reverse("register"),
            data
        )

        self.assertRedirects(
            response,
            reverse("login"),
            fetch_redirect_response=False
        )

        user = User.objects.get(username="new_athlete")

        self.assertEqual(user.email, "athlete@example.com")

        profile = UserProfile.objects.get(user=user)

        self.assertEqual(profile.role, "ATHLETE")
        self.assertTrue(
            AthleteProfile.objects.filter(
                user_profile=profile
            ).exists()
        )

    def test_coach_registration_creates_coach_profile(self):
        data = RegistrationFormTests().valid_registration_data()
        data["username"] = "new_coach"
        data["email"] = "coach@example.com"
        data["role"] = "COACH"

        response = self.client.post(
            reverse("register"),
            data
        )

        self.assertRedirects(
            response,
            reverse("login"),
            fetch_redirect_response=False
        )

        profile = UserProfile.objects.get(
            user__username="new_coach"
        )

        self.assertTrue(
            CoachProfile.objects.filter(
                user_profile=profile
            ).exists()
        )
