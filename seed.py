"""
Module for seeding the database with random data using Faker.
"""

import random
from datetime import date, timedelta
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Student, Group, Teacher, Subject, Grade
from db_config import DB_URL

engine = create_engine(DB_URL)
fake = Faker()

def seed():
    """Seed the database with random groups, teachers, subjects, students, and grades."""
    with Session(engine) as session:
        # Create groups
        groups = [Group(name=f"AD-10{i}") for i in range(1, 4)]
        session.add_all(groups)
        session.commit()
        # Create teachers
        teachers = [Teacher(name=fake.name()) for _ in range(random.randint(3, 5))]
        session.add_all(teachers)
        session.commit()
        # Create subjects
        subjects = [Subject(name=fake.word().capitalize(), teacher=random.choice(teachers)) for _ in range(random.randint(5, 8))]
        session.add_all(subjects)
        session.commit()
        # Create students
        students = [Student(name=fake.name(), group=random.choice(groups)) for _ in range(random.randint(30, 50))]
        session.add_all(students)
        session.commit()
        # Create grades
        for student in students:
            for subject in subjects:
                for _ in range(random.randint(10, 20)):
                    grade = Grade(
                        student=student,
                        subject=subject,
                        grade=round(random.uniform(60, 100), 2),
                        date_received=date.today() - timedelta(days=random.randint(1, 365))
                    )
                    session.add(grade)
        session.commit()
        print("Database seeded!")

if __name__ == "__main__":
    seed()
