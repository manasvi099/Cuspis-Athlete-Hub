
from datetime import date, time, timedelta

from django.test import TestCase

from admin_panel.models import TrainingProgram, FitnessClass


class TrainingProgramModelTests(TestCase):

    def test_training_program_creation(self):
        program = TrainingProgram.objects.create(
            title="Strength Training",
            description="Complete strength training program",
            duration_weeks=8,
            difficulty_level="BEGINNER",
            is_active=True
        )

        self.assertEqual(program.title, "Strength Training")
        self.assertEqual(program.duration_weeks, 8)
        self.assertTrue(program.is_active)

    def test_training_program_string(self):
        program = TrainingProgram.objects.create(
            title="Cardio Training",
            description="Cardio program",
            duration_weeks=6,
            difficulty_level="INTERMEDIATE",
            is_active=True
        )

        self.assertEqual(str(program), "Cardio Training")


class FitnessClassModelTests(TestCase):

    def test_fitness_class_creation(self):
        fitness_class = FitnessClass.objects.create(
            title="Yoga",
            description="Morning yoga session",
            class_date=date.today() + timedelta(days=14),
            start_time=time(9, 0),
            end_time=time(10, 0),
            capacity=20,
            is_active=True
        )

        self.assertEqual(fitness_class.title, "Yoga")
        self.assertEqual(fitness_class.capacity, 20)
        self.assertTrue(fitness_class.is_active)

    def test_fitness_class_string(self):
        fitness_class = FitnessClass.objects.create(
            title="Zumba",
            description="Dance fitness session",
            class_date=date.today() + timedelta(days=14),
            start_time=time(10, 0),
            end_time=time(11, 0),
            capacity=25,
            is_active=True
        )

        self.assertEqual(str(fitness_class), "Zumba")
