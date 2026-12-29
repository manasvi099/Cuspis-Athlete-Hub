
from datetime import date, timedelta
from random import Random

from django.core.management.base import BaseCommand
from django.db import transaction

from athlete.models import AthleteProfile, FitnessRecord


class Command(BaseCommand):
    help = "Create realistic sample fitness records for athletes"

    @transaction.atomic
    def handle(self, *args, **options):
        rng = Random(20261229)

        workouts = [
            ("Morning Cardio", 35, 220),
            ("Strength Training", 50, 320),
            ("Full Body Workout", 45, 280),
            ("Yoga and Flexibility", 40, 150),
            ("Outdoor Running", 30, 260),
            ("Cycling Session", 45, 300),
            ("Core Strength", 25, 170),
            ("Upper Body Training", 40, 250),
            ("Lower Body Training", 45, 290),
            ("Functional Fitness", 35, 240),
            ("Swimming Practice", 40, 310),
            ("Mobility and Recovery", 30, 110),
        ]

        notes = [
            "Completed the session comfortably and maintained a steady pace.",
            "Focused on proper form and controlled movements throughout.",
            "Felt energetic and completed the planned workout.",
            "Improving endurance gradually with consistent practice.",
            "Took short breaks between sets and completed the session.",
            "Worked on technique and maintained good workout discipline.",
            "A productive session with steady progress.",
            "Focused on consistency rather than increasing intensity.",
            "Completed the planned exercises and stretching routine.",
            "Good effort today with balanced strength and stamina work.",
        ]

        created_count = 0

        for athlete in AthleteProfile.objects.select_related(
            "user_profile__user"
        ).order_by("id"):

            existing_count = FitnessRecord.objects.filter(
                athlete=athlete
            ).count()

            records_needed = max(0, 5 - existing_count)

            for _ in range(records_needed):
                workout, base_duration, base_calories = rng.choice(workouts)

                record_date = date.today() - timedelta(
                    days=rng.randint(1, 180)
                )

                weight = athlete.weight

                if weight is not None:
                    weight = round(
                        weight + rng.uniform(-1.5, 1.5), 1
                    )

                duration = max(
                    15, base_duration + rng.randint(-10, 15)
                )

                calories = max(
                    50, base_calories + rng.randint(-50, 70)
                )

                FitnessRecord.objects.create(
                    athlete=athlete,
                    record_date=record_date,
                    weight=weight,
                    workout_name=workout,
                    duration_minutes=duration,
                    calories_burned=calories,
                    notes=rng.choice(notes),
                )

                created_count += 1

        total_records = FitnessRecord.objects.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {created_count} fitness records."
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Total fitness records now: {total_records}"
            )
        )
