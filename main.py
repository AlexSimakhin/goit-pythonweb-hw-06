"""
Module for CLI CRUD operations for Teacher and Group models.
"""

import argparse
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import Group, Teacher
from db_config import DB_URL

engine = create_engine(DB_URL)

def create_teacher(name):
    """Create a new teacher."""
    with Session(engine) as session:
        teacher = Teacher(name=name)
        session.add(teacher)
        session.commit()
        print(f"Teacher created: {teacher.id} {teacher.name}")

def list_teachers():
    """List all teachers."""
    with Session(engine) as session:
        teachers = session.execute(select(Teacher)).scalars().all()
        for t in teachers:
            print(f"{t.id}: {t.name}")

def update_teacher(teacher_id, name):
    """Update a teacher's name by id."""
    with Session(engine) as session:
        teacher = session.get(Teacher, teacher_id)
        if teacher:
            teacher.name = name
            session.commit()
            print(f"Teacher updated: {teacher.id} {teacher.name}")
        else:
            print("Teacher not found")

def remove_teacher(teacher_id):
    """Remove a teacher by id."""
    with Session(engine) as session:
        teacher = session.get(Teacher, teacher_id)
        if teacher:
            session.delete(teacher)
            session.commit()
            print(f"Teacher removed: {teacher_id}")
        else:
            print("Teacher not found")

def create_group(name):
    """Create a new group."""
    with Session(engine) as session:
        group = Group(name=name)
        session.add(group)
        session.commit()
        print(f"Group created: {group.id} {group.name}")

def list_groups():
    """List all groups."""
    with Session(engine) as session:
        groups = session.execute(select(Group)).scalars().all()
        for g in groups:
            print(f"{g.id}: {g.name}")

def update_group(group_id, name):
    """Update a group's name by id."""
    with Session(engine) as session:
        group = session.get(Group, group_id)
        if group:
            group.name = name
            session.commit()
            print(f"Group updated: {group.id} {group.name}")
        else:
            print("Group not found")

def remove_group(group_id):
    """Remove a group by id."""
    with Session(engine) as session:
        group = session.get(Group, group_id)
        if group:
            session.delete(group)
            session.commit()
            print(f"Group removed: {group_id}")
        else:
            print("Group not found")

def main():
    """Main function to parse CLI arguments and execute actions."""
    parser = argparse.ArgumentParser(description="CLI for CRUD operations")
    parser.add_argument('-a', '--action', required=True, choices=['create', 'list', 'update', 'remove'])
    parser.add_argument('-m', '--model', required=True, choices=['Teacher', 'Group'])
    parser.add_argument('--id', type=int)
    parser.add_argument('-n', '--name')
    args = parser.parse_args()

    if args.model == 'Teacher':
        if args.action == 'create':
            create_teacher(args.name)
        elif args.action == 'list':
            list_teachers()
        elif args.action == 'update':
            update_teacher(args.id, args.name)
        elif args.action == 'remove':
            remove_teacher(args.id)
    elif args.model == 'Group':
        if args.action == 'create':
            create_group(args.name)
        elif args.action == 'list':
            list_groups()
        elif args.action == 'update':
            update_group(args.id, args.name)
        elif args.action == 'remove':
            remove_group(args.id)

if __name__ == "__main__":
    main()
