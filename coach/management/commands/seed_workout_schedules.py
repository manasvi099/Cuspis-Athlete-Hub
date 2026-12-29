
from datetime import timedelta, time

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from athlete.models import AthleteProfile
from coach.models import CoachProfile, WorkoutSchedule


class Command(BaseCommand):
    help = "Create sample workout schedules for athletes"

    WORKOUTS = [
        (
            "Foundation Strength Session",
            "Build strength through controlled movements and proper exercise technique."
        ),
        (
            "Cardio Endurance Builder",
            "Improve cardiovascular endurance with a balanced cardio training session."
        ),
        (
            "Core Stability Training",
            "Develop core strength and stability through focused abdominal exercises."
        ),
        (
            "Mobility and Recovery",
            "Improve flexibility, joint mobility and recovery through guided movements."
        ),
        (
            "Lower Body Strength",
            "Train the major lower-body muscle groups with suitable strength exercises."
        ),
        (
            "Upper Body Technique",
            "Work on upper-body strength while maintaining correct posture and technique."
        ),
        (
            "Functional Movement Practice",
            "Improve everyday movement patterns, coordination and overall body control."
        ),
        (
            "Interval Conditioning",
            "Develop stamina with structured intervals and appropriate recovery periods."
        ),
        (
            "Balance and Flexibility",
            "Improve balance, flexibility and body awareness through controlled exercises."
        ),
        (
            "Full Body Strength Circuit",
            "Complete a full-body circuit covering major muscle groups."
        ),
        (
            "Agility and Coordination",
            "Develop agility, coordination and movement control through practical drills."
        ),
        (
            "Progressive Endurance Session",
            "Gradually improve workout endurance with a progressive training routine."
        ),
    ]

    def handle(self, *args, **options):
        athletes = list(
            AthleteProfile.objects.select_related(
                "user_profile__user"
            ).order_by("id")
        )

        coaches = list(
            CoachProfile.objects.filter(
                is_approved=True
            ).select_related(
                "user_profile__user"
            ).order_by("id")
        )

        if not athletes:
            self.stdout.write(
                self.style.WARNING("No athlete profiles found.")
            )
            return

        if not coaches:
            self.stdout.write(
                self.style.ERROR("No approved coaches found.")
            )
            return

        today = timezone.localdate()
        created_count = 0
        skipped_count = 0

        with transaction.atomic():
            for athlete_index, athlete in enumerate(athletes):

                existing_count = WorkoutSchedule.objects.filter(
                    athlete=athlete
                ).count()

                if existing_count >= 3:
                    skipped_count += 1
                    continue

                for session_index in range(existing_count, 3):

                    workout_index = (
                        athlete_index * 3 + session_index
                    ) % len(self.WORKOUTS)

                    workout_name, base_description = self.WORKOUTS[
                        workout_index
                    ]

                    workout_date = today + timedelta(
                        days=((athlete_index * 3 + session_index * 2) % 28) + 1
                    )

                    coach = coaches[
                        (athlete_index + session_index) % len(coaches)
                    ]

                    start_hour = 6 + (
                        (athlete_index + session_index) % 10
                    )

                    start_minute = (
                        30 if (athlete_index + session_index) % 2 else 0
                    )

                    start_time = time(
                        hour=start_hour,
                        minute=start_minute
                    )

                    end_hour = start_hour + 1

                    if end_hour >= 24:
                        end_hour = 23

                    end_time = time(
                        hour=end_hour,
                        minute=start_minute
                    )

                    fitness_level = athlete.fitness_level.title()
                    fitness_goal = athlete.fitness_goal or "overall fitness"

                    description = (
                        f"{base_description} "
                        f"This session is planned for a {fitness_level} "
                        f"fitness level, with attention to the athlete's "
                        f"goal of {fitness_goal}."
                    )

                    schedule, created = WorkoutSchedule.objects.get_or_create(
                        athlete=athlete,
                        workout_name=workout_name,
                        workout_date=workout_date,
                        defaults={
                            "coach": coach,
                            "description": description,
                            "start_time": start_time,
                            "end_time": end_time,
                        }
                    )

                    if created:
                        created_count += 1
                    else:
                        skipped_count += 1

        total_schedules = WorkoutSchedule.objects.count()

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {created_count} workout schedules."
            )
        )
        self.stdout.write(
            f"Skipped existing schedules: {skipped_count}"
        )
        self.stdout.write(
            f"Total workout schedules now: {total_schedules}"
        )
