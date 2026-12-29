from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from athlete.models import AthleteProfile
from membership_app.models import MembershipPlan, AthleteMembership


class Command(BaseCommand):
    help = "Create sample membership plans and athlete memberships"

    PLANS = [
        {
            "name": "Monthly Fitness Plan",
            "plan_type": "MONTHLY",
            "description": "A flexible monthly membership for regular gym access and general fitness training.",
            "duration_days": 30,
            "price": "999.00",
        },
        {
            "name": "Quarterly Fitness Plan",
            "plan_type": "QUARTERLY",
            "description": "A three-month membership designed for consistent training and measurable fitness progress.",
            "duration_days": 90,
            "price": "2499.00",
        },
        {
            "name": "Yearly Fitness Plan",
            "plan_type": "YEARLY",
            "description": "A twelve-month membership for long-term fitness development and regular training.",
            "duration_days": 365,
            "price": "8999.00",
        },
    ]

    def handle(self, *args, **options):
        today = timezone.localdate()
        created_plans = 0
        created_memberships = 0
        skipped_memberships = 0

        with transaction.atomic():
            plans = []

            for plan_data in self.PLANS:
                plan, created = MembershipPlan.objects.get_or_create(
                    name=plan_data["name"],
                    defaults=plan_data,
                )
                plans.append(plan)

                if created:
                    created_plans += 1

            athletes = list(AthleteProfile.objects.all().order_by("id"))

            if not athletes:
                self.stdout.write(self.style.WARNING("No athletes found."))
                return

            for index, athlete in enumerate(athletes):
                if AthleteMembership.objects.filter(athlete=athlete).exists():
                    skipped_memberships += 1
                    continue

                plan = plans[index % len(plans)]
                start_date = today
                end_date = start_date + timedelta(days=plan.duration_days - 1)

                AthleteMembership.objects.create(
                    athlete=athlete,
                    membership_plan=plan,
                    start_date=start_date,
                    end_date=end_date,
                    status="ACTIVE",
                )
                created_memberships += 1

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(
            f"New membership plans created: {created_plans}"
        ))
        self.stdout.write(self.style.SUCCESS(
            f"New athlete memberships created: {created_memberships}"
        ))
        self.stdout.write(f"Existing memberships skipped: {skipped_memberships}")
        self.stdout.write(f"Total membership plans: {MembershipPlan.objects.count()}")
        self.stdout.write(f"Total athlete memberships: {AthleteMembership.objects.count()}")
