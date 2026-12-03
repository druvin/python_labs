import json
from pathlib import Path

from src.lab_08.models import (
    student_to_dict,
    student_from_dict,
    format_student
)


def students_to_json(students, path):
    data = []

    for student in students:
        data.append(student_to_dict(student))

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON должен содержать список студентов")

    students = []
    errors = []

    for i, record in enumerate(data, start=1):
        try:
            students.append(student_from_dict(record))

        except ValueError as error:
            errors.append(f"Запись {i}: {error}")

    if errors:
        print(f"Пропущено записей: {len(errors)}")

        for error in errors:
            print(error)

    return students


def main():
    print("Чтение корректного JSON:")

    students = students_from_json(
        "data/lab_08/students_input.json"
    )

    for student in students:
        print(format_student(student))

    students_to_json(
        students,
        "data/lab_08/students_output.json"
    )

    restored = students_from_json(
        "data/lab_08/students_output.json"
    )

    print("Сохранено записей:", len(students))
    print("Данные совпадают после повторного чтения:",
          restored == students)

    print("\nЧтение JSON с ошибками:")

    good = students_from_json(
        "data/lab_08/students_bad.json"
    )

    print("Прочитано корректных записей:", len(good))


if __name__ == "__main__":
    main()