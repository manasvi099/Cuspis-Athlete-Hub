
from datetime import date
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction

from accounts.models import UserProfile
from athlete.models import AthleteProfile


ATHLETES = [
    ("Aarohi", "Patel", "FEMALE", "1999-03-14", 158, 54, "Build overall strength and improve stamina", "BEGINNER"),
    ("Krish", "Sharma", "MALE", "2001-07-22", 176, 72, "Develop muscle strength and improve posture", "INTERMEDIATE"),
    ("Diya", "Mehta", "FEMALE", "2002-01-09", 162, 57, "Improve flexibility and maintain an active lifestyle", "BEGINNER"),
    ("Reyansh", "Desai", "MALE", "1998-11-18", 181, 84, "Improve cardiovascular endurance", "ADVANCED"),
    ("Mira", "Shah", "FEMALE", "2000-05-27", 155, 51, "Build consistency with strength training", "INTERMEDIATE"),
    ("Ayaan", "Khan", "MALE", "2003-09-12", 173, 68, "Increase stamina and improve general fitness", "BEGINNER"),
    ("Ira", "Joshi", "FEMALE", "1997-02-06", 160, 60, "Improve core strength and mobility", "INTERMEDIATE"),
    ("Vivaan", "Reddy", "MALE", "1999-12-30", 179, 78, "Improve athletic performance and agility", "ADVANCED"),
    ("Saanvi", "Nair", "FEMALE", "2001-04-19", 164, 56, "Develop a balanced weekly fitness routine", "BEGINNER"),
    ("Arnav", "Kapoor", "MALE", "2000-08-03", 174, 75, "Build lean muscle and improve endurance", "INTERMEDIATE"),
    ("Myra", "Iyer", "FEMALE", "2004-06-15", 157, 49, "Improve flexibility and basic strength", "BEGINNER"),
    ("Rudra", "Verma", "MALE", "1996-10-24", 183, 88, "Improve strength and conditioning", "ADVANCED"),
    ("Kiara", "Bose", "FEMALE", "1998-01-31", 166, 62, "Maintain fitness through strength and cardio", "INTERMEDIATE"),
    ("Atharv", "Kulkarni", "MALE", "2002-12-11", 170, 66, "Prepare for recreational football", "INTERMEDIATE"),
    ("Anvi", "Chopra", "FEMALE", "2003-05-08", 159, 53, "Improve stamina and daily activity levels", "BEGINNER"),
    ("Kabir", "Malhotra", "MALE", "1997-07-17", 177, 81, "Improve muscle definition and lifting technique", "ADVANCED"),
    ("Tara", "Menon", "FEMALE", "2001-09-26", 163, 58, "Build core stability and flexibility", "INTERMEDIATE"),
    ("Dev", "Trivedi", "MALE", "1999-02-13", 172, 70, "Improve running endurance", "INTERMEDIATE"),
    ("Rhea", "Sethi", "FEMALE", "2000-11-05", 161, 55, "Develop strength and improve balance", "BEGINNER"),
    ("Yash", "Bhatia", "MALE", "2004-03-21", 178, 73, "Build a foundation in resistance training", "BEGINNER"),
    ("Navya", "Pandey", "FEMALE", "1996-08-29", 167, 64, "Maintain an active routine and improve stamina", "ADVANCED"),
    ("Dhruv", "Shetty", "MALE", "2001-01-16", 185, 86, "Improve speed and agility for sports", "ADVANCED"),
    ("Pari", "Gill", "FEMALE", "2002-10-07", 154, 50, "Improve general fitness and flexibility", "BEGINNER"),
    ("Om", "Pillai", "MALE", "1998-04-02", 175, 77, "Increase strength through structured workouts", "INTERMEDIATE"),
    ("Aisha", "Qureshi", "FEMALE", "2003-07-13", 160, 59, "Build stamina and improve cardiovascular health", "BEGINNER"),
    ("Manav", "Ghosh", "MALE", "1995-12-19", 180, 82, "Maintain strength and improve mobility", "ADVANCED"),
    ("Nitya", "Rao", "FEMALE", "1999-06-23", 165, 61, "Improve posture and core strength", "INTERMEDIATE"),
    ("Samar", "Jain", "MALE", "2002-02-28", 171, 69, "Develop endurance for long-distance running", "INTERMEDIATE"),
    ("Zoya", "Ansari", "FEMALE", "2001-12-04", 158, 52, "Create a consistent fitness habit", "BEGINNER"),
    ("Parth", "Vyas", "MALE", "1997-09-09", 182, 90, "Improve conditioning and functional strength", "ADVANCED"),
    ("Aadhya", "Mishra", "FEMALE", "2004-01-25", 156, 48, "Improve strength and confidence in the gym", "BEGINNER"),
    ("Neil", "Fernandes", "MALE", "2000-05-14", 176, 74, "Improve swimming fitness and endurance", "INTERMEDIATE"),
    ("Ishita", "Agarwal", "FEMALE", "1998-12-08", 163, 57, "Maintain fitness with yoga and strength work", "INTERMEDIATE"),
    ("Ritvik", "Mukherjee", "MALE", "2003-03-17", 174, 71, "Improve athletic coordination", "BEGINNER"),
    ("Samaira", "Dutta", "FEMALE", "2002-08-20", 168, 63, "Improve stamina and full-body strength", "INTERMEDIATE"),
    ("Kartik", "Saxena", "MALE", "1996-06-01", 179, 85, "Build strength and improve workout consistency", "ADVANCED"),
    ("Avni", "Thakur", "FEMALE", "2000-02-11", 159, 54, "Improve mobility and general conditioning", "BEGINNER"),
    ("Shaurya", "Arora", "MALE", "2001-10-29", 184, 80, "Develop speed and endurance for basketball", "INTERMEDIATE"),
    ("Mahi", "Pawar", "FEMALE", "1997-04-16", 161, 58, "Build strength and maintain healthy habits", "INTERMEDIATE"),
    ("Raghav", "Bansal", "MALE", "1999-08-25", 173, 76, "Improve cardiovascular fitness", "BEGINNER"),
    ("Esha", "Srinivasan", "FEMALE", "2003-11-12", 166, 60, "Improve flexibility and core control", "INTERMEDIATE"),
    ("Advik", "Chawla", "MALE", "2002-05-06", 177, 72, "Develop muscle strength and better technique", "INTERMEDIATE"),
    ("Prisha", "Kamat", "FEMALE", "1995-09-30", 164, 62, "Maintain strength and improve mobility", "ADVANCED"),
    ("Nakul", "Sood", "MALE", "2004-07-02", 169, 64, "Build a regular exercise routine", "BEGINNER"),
    ("Lavanya", "Krishnan", "FEMALE", "2001-03-28", 157, 53, "Improve stamina through cardio and strength", "INTERMEDIATE"),
    ("Keshav", "Rana", "MALE", "1998-01-20", 181, 83, "Improve functional strength and balance", "ADVANCED"),
    ("Sia", "Bhatt", "FEMALE", "2002-06-09", 160, 56, "Build confidence with resistance training", "BEGINNER"),
    ("Harsh", "Madan", "MALE", "2000-12-14", 175, 79, "Improve endurance and overall conditioning", "INTERMEDIATE"),
    ("Aanya", "Lal", "FEMALE", "1999-10-03", 162, 59, "Maintain an active lifestyle and improve flexibility", "INTERMEDIATE"),
    ("Pranav", "Purohit", "MALE", "1997-05-22", 178, 87, "Improve strength and training discipline", "ADVANCED"),
]


class Command(BaseCommand):
    help = "Create 50 fictional sample athlete profiles"

    @transaction.atomic
    def handle(self, *args, **options):
        created_count = 0
        skipped_count = 0

        for index, data in enumerate(ATHLETES, start=1):
            first_name, last_name, gender, dob, height, weight, goal, level = data
            username = f"sample_athlete_{index:02d}"

            if User.objects.filter(username=username).exists():
                skipped_count += 1
                continue

            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=f"{username}@example.com",
            )
            user.set_unusable_password()
            user.save(update_fields=["password"])

            profile = UserProfile.objects.create(
                user=user,
                role="ATHLETE",
                phone="",
                date_of_birth=date.fromisoformat(dob),
                gender=gender,
                address="",
            )

            AthleteProfile.objects.create(
                user_profile=profile,
                height=height,
                weight=weight,
                fitness_goal=goal,
                fitness_level=level,
            )

            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Completed. Created: {created_count}, Skipped existing: {skipped_count}"
            )
        )
        self.stdout.write(
            "These are fictional sample profiles for project demonstration."
        )
