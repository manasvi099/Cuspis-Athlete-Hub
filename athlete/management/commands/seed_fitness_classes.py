
from datetime import date, time, timedelta

from django.core.management.base import BaseCommand
from django.db import transaction

from admin_panel.models import FitnessClass


FITNESS_CLASSES = [
    {
        "title": "Strength and Conditioning",
        "description": "A structured session focused on building muscular strength, improving endurance and developing proper exercise techniques.",
        "days_ahead": 2,
        "start_time": time(7, 0),
        "end_time": time(8, 0),
        "capacity": 20,
    },
    {
        "title": "HIIT Cardio Training",
        "description": "A guided high-intensity interval session combining cardio movements with recovery periods to improve stamina and cardiovascular fitness.",
        "days_ahead": 3,
        "start_time": time(8, 0),
        "end_time": time(8, 45),
        "capacity": 18,
    },
    {
        "title": "Functional Fitness",
        "description": "Practical movement training designed to improve balance, coordination, mobility and everyday physical performance.",
        "days_ahead": 4,
        "start_time": time(9, 0),
        "end_time": time(10, 0),
        "capacity": 16,
    },
    {
        "title": "Pilates and Core Stability",
        "description": "A controlled workout focusing on core strength, posture, flexibility and body awareness through guided Pilates exercises.",
        "days_ahead": 5,
        "start_time": time(10, 0),
        "end_time": time(11, 0),
        "capacity": 15,
    },
    {
        "title": "Indoor Cycling",
        "description": "An instructor-led cycling session with varied resistance levels to develop leg strength and cardiovascular endurance.",
        "days_ahead": 6,
        "start_time": time(17, 0),
        "end_time": time(17, 45),
        "capacity": 20,
    },
    {
        "title": "Beginner Strength Basics",
        "description": "A welcoming introduction to resistance training, covering safe movement patterns, basic equipment use and workout confidence.",
        "days_ahead": 7,
        "start_time": time(7, 30),
        "end_time": time(8, 30),
        "capacity": 18,
    },
    {
        "title": "Boxing Fitness",
        "description": "A fitness-focused boxing session combining footwork, controlled combinations and conditioning exercises.",
        "days_ahead": 8,
        "start_time": time(18, 0),
        "end_time": time(19, 0),
        "capacity": 16,
    },
    {
        "title": "Mobility and Stretching",
        "description": "A recovery-oriented class using guided stretches and mobility drills to support flexibility and comfortable movement.",
        "days_ahead": 9,
        "start_time": time(8, 0),
        "end_time": time(8, 45),
        "capacity": 20,
    },
    {
        "title": "Athletic Agility Training",
        "description": "A progressive session working on coordination, footwork, balance and movement control for recreational sports performance.",
        "days_ahead": 10,
        "start_time": time(17, 0),
        "end_time": time(18, 0),
        "capacity": 15,
    },
]


class Command(BaseCommand):
    help = "Create additional sample fitness classes"

    @transaction.atomic
    def handle(self, *args, **options):
        created_count = 0
        skipped_count = 0

        for item in FITNESS_CLASSES:
            if FitnessClass.objects.filter(
                title=item["title"]
            ).exists():
                skipped_count += 1
                continue

            FitnessClass.objects.create(
                title=item["title"],
                description=item["description"],
                class_date=date.today() + timedelta(
                    days=item["days_ahead"]
                ),
                start_time=item["start_time"],
                end_time=item["end_time"],
                capacity=item["capacity"],
                is_active=True,
            )

            created_count += 1

        total = FitnessClass.objects.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"Created: {created_count}, Skipped: {skipped_count}"
            )
        )
        self.stdout.write(
            self.style.SUCCESS(f"Total Fitness Classes: {total}")
        )
