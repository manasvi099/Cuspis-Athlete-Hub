
from datetime import date
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction

from accounts.models import UserProfile
from coach.models import CoachProfile


COACHES = [
    {
        "first_name": "Aarav", "last_name": "Mehta",
        "specialization": "Strength and Conditioning",
        "experience": 9,
        "qualification": "B.Sc. Sports Science",
        "certification": "Certified Strength and Conditioning Specialist",
        "bio": "Aarav works with people who want to build strength without rushing the process. His sessions focus on sound technique, steady progression and practical routines that fit around work and family commitments."
    },
    {
        "first_name": "Riya", "last_name": "Shah",
        "specialization": "Yoga and Mobility",
        "experience": 7,
        "qualification": "M.A. Yoga",
        "certification": "RYT-500 Yoga Teacher Certification",
        "bio": "Riya combines traditional yoga practice with simple mobility exercises. She enjoys helping beginners become comfortable with movement and guiding regular practitioners towards better balance, breathing and flexibility."
    },
    {
        "first_name": "Kabir", "last_name": "Desai",
        "specialization": "Sports Performance",
        "experience": 11,
        "qualification": "B.P.Ed.",
        "certification": "Sports Performance Coaching Certificate",
        "bio": "Kabir has a practical approach to sports training. He plans sessions around agility, coordination and conditioning, with particular attention to the demands of each athlete's sport."
    },
    {
        "first_name": "Ananya", "last_name": "Rao",
        "specialization": "Pilates and Core Training",
        "experience": 6,
        "qualification": "B.Sc. Exercise Science",
        "certification": "Mat Pilates Instructor Certification",
        "bio": "Ananya teaches controlled, purposeful movement with an emphasis on core stability and posture. Her classes are structured to help members understand each exercise rather than simply follow repetitions."
    },
    {
        "first_name": "Dev", "last_name": "Patel",
        "specialization": "Functional Fitness",
        "experience": 8,
        "qualification": "Diploma in Fitness Training",
        "certification": "Certified Functional Training Specialist",
        "bio": "Dev enjoys designing workouts based on everyday movements such as lifting, carrying, pushing and pulling. He adapts exercise difficulty to suit each member's current ability and confidence."
    },
    {
        "first_name": "Meera", "last_name": "Nair",
        "specialization": "Women's Fitness",
        "experience": 10,
        "qualification": "M.Sc. Physical Education",
        "certification": "Women's Fitness Specialist",
        "bio": "Meera creates approachable training plans for women at different fitness levels. Her coaching emphasizes strength, consistency and a comfortable training environment."
    },
    {
        "first_name": "Ishaan", "last_name": "Kapoor",
        "specialization": "Weight Management",
        "experience": 12,
        "qualification": "B.Sc. Nutrition and Dietetics",
        "certification": "Weight Management Coach Certificate",
        "bio": "Ishaan helps members develop realistic exercise habits instead of relying on short-term routines. He tracks progress through manageable goals and encourages a balanced approach to fitness."
    },
    {
        "first_name": "Nisha", "last_name": "Iyer",
        "specialization": "Dance Fitness",
        "experience": 5,
        "qualification": "Bachelor of Performing Arts",
        "certification": "Group Exercise Instructor Certificate",
        "bio": "Nisha brings music and movement together in energetic group sessions. She makes sure routines are easy to follow, with lower-impact alternatives for members who prefer a gentler pace."
    },
    {
        "first_name": "Arjun", "last_name": "Malhotra",
        "specialization": "Athletic Conditioning",
        "experience": 13,
        "qualification": "M.P.Ed.",
        "certification": "Advanced Athletic Conditioning Certificate",
        "bio": "Arjun plans conditioning sessions for athletes who need better stamina, speed and movement control. He values measurable progress and gives attention to recovery between demanding sessions."
    },
    {
        "first_name": "Kavya", "last_name": "Joshi",
        "specialization": "Posture and Corrective Exercise",
        "experience": 8,
        "qualification": "B.Sc. Physiotherapy",
        "certification": "Corrective Exercise Specialist",
        "bio": "Kavya focuses on movement quality and basic postural awareness. She helps members understand their movement patterns and uses suitable exercises within her coaching scope."
    },
    {
        "first_name": "Rahul", "last_name": "Verma",
        "specialization": "Bodybuilding",
        "experience": 14,
        "qualification": "Diploma in Sports and Fitness",
        "certification": "Certified Personal Trainer",
        "bio": "Rahul has spent years coaching resistance training. He helps members learn proper lifting technique, organize their weekly workouts and make gradual improvements in strength and muscle development."
    },
    {
        "first_name": "Sana", "last_name": "Khan",
        "specialization": "Aerobic Fitness",
        "experience": 6,
        "qualification": "B.P.Ed.",
        "certification": "Aerobics and Group Fitness Certification",
        "bio": "Sana enjoys making cardio sessions welcoming for people who are new to structured exercise. Her classes combine simple routines, varied intensity and plenty of encouragement."
    },
    {
        "first_name": "Dhruv", "last_name": "Trivedi",
        "specialization": "Endurance Training",
        "experience": 10,
        "qualification": "M.Sc. Sports Science",
        "certification": "Endurance Coaching Certificate",
        "bio": "Dhruv works with runners and fitness enthusiasts who want to improve their endurance. His plans balance training volume, pacing and recovery so members can build capacity sensibly."
    },
    {
        "first_name": "Pooja", "last_name": "Menon",
        "specialization": "Senior Fitness",
        "experience": 15,
        "qualification": "M.P.Ed.",
        "certification": "Senior Fitness Instructor Certification",
        "bio": "Pooja adapts exercise sessions for older adults, keeping balance, mobility and confidence in mind. She prefers clear instructions and steady progress over unnecessarily complicated routines."
    },
    {
        "first_name": "Vivaan", "last_name": "Sethi",
        "specialization": "Cross Training",
        "experience": 7,
        "qualification": "B.Sc. Physical Education",
        "certification": "Cross Training Coach Certificate",
        "bio": "Vivaan builds varied sessions that combine resistance work, cardio and bodyweight movements. He likes keeping training interesting while making sure members learn safe exercise technique."
    },
    {
        "first_name": "Isha", "last_name": "Kulkarni",
        "specialization": "Flexibility Training",
        "experience": 5,
        "qualification": "Diploma in Yoga Education",
        "certification": "Flexibility and Mobility Instructor",
        "bio": "Isha teaches flexibility through patient, progressive practice. She encourages members to work within a comfortable range of motion and avoid forcing stretches."
    },
    {
        "first_name": "Aditya", "last_name": "Reddy",
        "specialization": "Football Fitness",
        "experience": 9,
        "qualification": "B.P.Ed.",
        "certification": "Football Fitness Coaching Certificate",
        "bio": "Aditya's sessions focus on the physical demands of football, including acceleration, agility and repeated effort. He enjoys helping players prepare for both training and match conditions."
    },
    {
        "first_name": "Tara", "last_name": "Chopra",
        "specialization": "Pre and Postnatal Fitness",
        "experience": 8,
        "qualification": "B.Sc. Exercise Science",
        "certification": "Pre and Postnatal Fitness Certification",
        "bio": "Tara specializes in adapting general fitness sessions for different stages of motherhood. She emphasizes individual needs and recommends appropriate medical clearance before exercise where necessary."
    },
    {
        "first_name": "Kunal", "last_name": "Bhatia",
        "specialization": "Boxing Fitness",
        "experience": 11,
        "qualification": "Diploma in Physical Education",
        "certification": "Boxing Fitness Instructor Certificate",
        "bio": "Kunal uses boxing-inspired drills to develop coordination, footwork and cardiovascular fitness. His sessions are suitable for fitness practice and are not presented as professional fight training."
    },
    {
        "first_name": "Simran", "last_name": "Gill",
        "specialization": "Group Fitness",
        "experience": 6,
        "qualification": "Bachelor of Physical Education",
        "certification": "Group Exercise Leadership Certificate",
        "bio": "Simran enjoys working with groups and keeping sessions lively without leaving beginners behind. She offers exercise variations so members can participate at a level that suits them."
    },
    {
        "first_name": "Manav", "last_name": "Pillai",
        "specialization": "Calisthenics",
        "experience": 7,
        "qualification": "B.Sc. Sports Studies",
        "certification": "Bodyweight Training Specialist",
        "bio": "Manav teaches bodyweight strength through a progression of manageable exercises. His coaching starts with foundational control and gradually introduces more challenging movements."
    },
    {
        "first_name": "Aditi", "last_name": "Bose",
        "specialization": "Nutrition and Fitness Education",
        "experience": 9,
        "qualification": "M.Sc. Nutrition",
        "certification": "Sports Nutrition Education Certificate",
        "bio": "Aditi helps members understand the relationship between everyday food choices and training routines. Her work focuses on practical nutrition education and habits that are easier to maintain."
    },
    {
        "first_name": "Rohan", "last_name": "Shetty",
        "specialization": "Swimming Conditioning",
        "experience": 12,
        "qualification": "B.P.Ed.",
        "certification": "Aquatic Fitness Coaching Certificate",
        "bio": "Rohan has an interest in swimming and land-based conditioning for swimmers. He works on general strength, mobility and stamina to complement pool training."
    },
    {
        "first_name": "Neha", "last_name": "Pandey",
        "specialization": "Beginner Fitness",
        "experience": 4,
        "qualification": "Diploma in Personal Training",
        "certification": "Certified Fitness Instructor",
        "bio": "Neha works with people taking their first steps into regular exercise. She breaks workouts into simple parts and helps members build confidence before increasing the difficulty."
    },
    {
        "first_name": "Siddharth", "last_name": "Ghosh",
        "specialization": "Recovery and Mobility Training",
        "experience": 10,
        "qualification": "B.Sc. Exercise Physiology",
        "certification": "Mobility and Recovery Specialist",
        "bio": "Siddharth includes mobility drills and recovery-focused movement in general fitness programmes. He encourages members to respect rest days and seek clinical care for injuries or persistent pain."
    },
]


class Command(BaseCommand):
    help = "Create 25 fictional sample coach profiles"

    @transaction.atomic
    def handle(self, *args, **options):
        created_count = 0
        skipped_count = 0

        for index, data in enumerate(COACHES, start=1):
            username = f"sample_coach_{index:02d}"

            if User.objects.filter(username=username).exists():
                skipped_count += 1
                continue

            user = User.objects.create_user(
                username=username,
                first_name=data["first_name"],
                last_name=data["last_name"],
                email=f"{username}@example.com",
            )
            user.set_unusable_password()
            user.save(update_fields=["password"])

            profile = UserProfile.objects.create(
                user=user,
                role="COACH",
                gender="",
                phone="",
                address="",
            )

            CoachProfile.objects.create(
                user_profile=profile,
                specialization=data["specialization"],
                experience_years=data["experience"],
                qualification=data["qualification"],
                certification=data["certification"],
                bio=data["bio"],
                is_approved=True,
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
