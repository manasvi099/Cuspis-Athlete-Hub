
from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from athlete.models import AthleteProfile, FitnessClassBooking
from admin_panel.models import FitnessClass


class Command(BaseCommand):
    help = "Create realistic sample fitness class bookings"

    @transaction.atomic
    def handle(self, *args, **options):
        created_count = 0
        skipped_count = 0
        full_count = 0

        athletes = AthleteProfile.objects.select_related(
            "user_profile__user"
        ).order_by("id")

        fitness_classes = list(
            FitnessClass.objects.filter(
                is_active=True,
                class_date__gte=date.today()
            ).order_by("class_date", "start_time")
        )

        if not fitness_classes:
            self.stdout.write(
                self.style.WARNING(
                    "No upcoming active fitness classes found."
                )
            )
            return

        for athlete in athletes:
            existing_bookings = FitnessClassBooking.objects.filter(
                athlete=athlete
            )

            existing_count = existing_bookings.count()

            if existing_count >= 2:
                skipped_count += 1
                continue

            while existing_count < 2:
                booked_class_ids = set(
                    existing_bookings.values_list(
                        "fitness_class_id", flat=True
                    )
                )

                available_classes = []

                for fitness_class in fitness_classes:
                    if fitness_class.id in booked_class_ids:
                        continue

                    current_bookings = FitnessClassBooking.objects.filter(
                        fitness_class=fitness_class
                    ).count()

                    if current_bookings < fitness_class.capacity:
                        available_classes.append(
                            (current_bookings, fitness_class)
                        )

                if not available_classes:
                    full_count += 1
                    break

                # Prefer classes with fewer bookings.
                available_classes.sort(
                    key=lambda item: (
                        item[0] / max(item[1].capacity, 1),
                        item[0],
                        item[1].class_date,
                    )
                )

                selected_class = available_classes[0][1]

                FitnessClassBooking.objects.create(
                    athlete=athlete,
                    fitness_class=selected_class
                )

                created_count += 1
                existing_count += 1

        total_bookings = FitnessClassBooking.objects.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"New bookings created: {created_count}"
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Athletes already having 2 or more bookings: {skipped_count}"
            )
        )

        self.stdout.write(
            self.style.WARNING(
                f"Athletes needing bookings but with no available capacity: {full_count}"
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Total bookings in database: {total_bookings}"
            )
        )
