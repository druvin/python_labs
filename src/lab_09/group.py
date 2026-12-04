import csv
from pathlib import Path

from src.lab_08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student
)


def ensure_storage(path):
    path = Path(path)

    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
            writer.writeheader()


def load_students(path):
    ensure_storage(path)

    students = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Некорректный заголовок CSV")

        for i, row in enumerate(reader, start=2):
            if None in row or None in row.values():
                raise ValueError(f"Строка {i}: неверное количество полей")

            try:
                student = student_from_dict(row)
                students.append(student)

            except ValueError as error:
                raise ValueError(f"Строка {i}: {error}")

    return students


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    for student in students:
        validate_student(student)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)

        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    validate_student(student)

    students = load_students(path)
    students.append(student)

    save_students(path, students)


def list_students(path, sort_by=None):
    students = load_students(path)

    if sort_by is None:
        return students

    if sort_by not in ("fio", "gpa"):
        raise ValueError("Сортировка возможна только по fio или gpa")

    return sorted(students, key=lambda s: s[sort_by])


def find_students(path, substr):
    students = load_students(path)
    result = []

    for student in students:
        if substr.casefold() in student["fio"].casefold():
            result.append(student)

    return result


def remove_student(path, fio):
    students = load_students(path)
    remaining = []

    for student in students:
        if student["fio"] != fio:
            remaining.append(student)

    removed = len(students) - len(remaining)

    if removed > 0:
        save_students(path, remaining)

    return removed


def update_student(path, fio, **fields):
    for field in fields:
        if field not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {field}")

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            new_student = student.copy()
            new_student.update(fields)

            validate_student(new_student)

            students[i] = new_student
            save_students(path, students)

            return True

    return False