
from datetime import date, timedelta
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from accounts.models import UserProfile
from athlete.models import AthleteProfile
from membership_app.models import MembershipPlan, AthleteMembership


class MembershipModelTests(TestCase):

    def setUp(self):
        user = User.objects.create_user(
            username="membership_athlete",
            password="TestPass123!"
        )

        profile = UserProfile.objects.create(
            user=user,
            role="ATHLETE"
        )

        self.athlete = AthleteProfile.objects.create(
            user_profile=profile
        )

        self.plan = MembershipPlan.objects.create(
            name="Monthly Premium",
            plan_type="MONTHLY",
            description="Premium monthly membership",
            duration_days=30,
            price=Decimal("1500.00"),
            is_active=True
        )

    def test_membership_plan_creation(self):
        self.assertEqual(self.plan.name, "Monthly Premium")
        self.assertEqual(self.plan.price, Decimal("1500.00"))
        self.assertTrue(self.plan.is_active)

    def test_athlete_membership_creation(self):
        start = date.today()
        end = start + timedelta(days=30)

        membership = AthleteMembership.objects.create(
            athlete=self.athlete,
            membership_plan=self.plan,
            start_date=start,
            end_date=end,
            status="ACTIVE"
        )

        self.assertEqual(membership.athlete, self.athlete)
        self.assertEqual(membership.status, "ACTIVE")

    def test_membership_string(self):
        membership = AthleteMembership.objects.create(
            athlete=self.athlete,
            membership_plan=self.plan,
            start_date=date.today(),
            end_date=date.today() + timedelta(days=30)
        )

        self.assertEqual(
            str(membership),
            "membership_athlete - Monthly Premium"
        )

    def test_inactive_plan_can_be_identified(self):
        self.plan.is_active = False
        self.plan.save()

        self.assertFalse(
            MembershipPlan.objects.get(pk=self.plan.pk).is_active
        )


class MembershipAccessTests(TestCase):

    def setUp(self):
        athlete_user = User.objects.create_user(
            username="membership_access_athlete",
            password="TestPass123!"
        )

        profile = UserProfile.objects.create(
            user=athlete_user,
            role="ATHLETE"
        )

        AthleteProfile.objects.create(
            user_profile=profile
        )

        coach_user = User.objects.create_user(
            username="membership_access_coach",
            password="TestPass123!"
        )

        UserProfile.objects.create(
            user=coach_user,
            role="COACH"
        )

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(
            reverse("membership_plans")
        )

        self.assertRedirects(
            response,
            reverse("login") + "?next=" + reverse("membership_plans"),
            fetch_redirect_response=False
        )

    def test_logged_in_user_can_view_membership_plans(self):
        self.client.login(
            username="membership_access_athlete",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("membership_plans")
        )

        self.assertEqual(response.status_code, 200)

    def test_athlete_can_view_own_memberships(self):
        self.client.login(
            username="membership_access_athlete",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("my_memberships")
        )

        self.assertEqual(response.status_code, 200)

    def test_coach_cannot_view_athlete_memberships(self):
        self.client.login(
            username="membership_access_coach",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("my_memberships")
        )

        self.assertRedirects(
            response,
            reverse("home"),
            fetch_redirect_response=False
        )
