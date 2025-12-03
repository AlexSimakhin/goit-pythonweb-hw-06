"""
Module with select queries for the university database using SQLAlchemy sessions.
"""

from sqlalchemy import create_engine, func, desc, select
from sqlalchemy.orm import Session
from models import Student, Group, Subject, Grade
from db_config import DB_URL

engine = create_engine(DB_URL)

def select_1():
    """Top 5 students with the highest average grade across all subjects."""
    with Session(engine) as session:
        stmt = select(Student.name, func.avg(Grade.grade).label('avg_grade')).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5)
        result = session.execute(stmt).all()
        return result

def select_2(subject_id):
    """Student with the highest average grade in a specific subject."""
    with Session(engine) as session:
        stmt = select(Student.name, func.avg(Grade.grade).label('avg_grade')).join(Grade).filter(Grade.subject_id == subject_id).group_by(Student.id).order_by(desc('avg_grade')).limit(1)
        result = session.execute(stmt).first()
        return result

def select_3(subject_id):
    """Average grade by group for a specific subject."""
    with Session(engine) as session:
        stmt = select(Group.name, func.avg(Grade.grade)).join(Student).join(Grade).filter(Grade.subject_id == subject_id).group_by(Group.id)
        result = session.execute(stmt).all()
        return result

def select_4():
    """Average grade across all grades."""
    with Session(engine) as session:
        stmt = select(func.avg(Grade.grade))
        result = session.execute(stmt).scalar()
        return result

def select_5(teacher_id):
    """Courses taught by a specific teacher."""
    with Session(engine) as session:
        stmt = select(Subject.name).filter(Subject.teacher_id == teacher_id)
        result = session.execute(stmt).all()
        return result

def select_6(group_id):
    """List of students in a specific group."""
    with Session(engine) as session:
        stmt = select(Student.name).filter(Student.group_id == group_id)
        result = session.execute(stmt).all()
        return result

def select_7(group_id, subject_id):
    """Grades of students in a group for a specific subject."""
    with Session(engine) as session:
        stmt = select(Student.name, Grade.grade).join(Grade).filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        result = session.execute(stmt).all()
        return result

def select_8(teacher_id):
    """Average grade given by a specific teacher across their subjects."""
    with Session(engine) as session:
        stmt = select(func.avg(Grade.grade)).join(Subject).filter(Subject.teacher_id == teacher_id)
        result = session.execute(stmt).scalar()
        return result

def select_9(student_id):
    """List of courses attended by a specific student."""
    with Session(engine) as session:
        stmt = select(Subject.name).join(Grade).filter(Grade.student_id == student_id).distinct()
        result = session.execute(stmt).all()
        return result

def select_10(student_id, teacher_id):
    """List of courses taught to a specific student by a specific teacher."""
    with Session(engine) as session:
        stmt = select(Subject.name).join(Grade).filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id).distinct()
        result = session.execute(stmt).all()
        return result
