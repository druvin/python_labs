import argparse
import sys

from src.lab_08.models import make_student, format_student

from src.lab_09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student
)

DEFAULT_DB = "data/lab_09/students.csv"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Управление списком студентов"
    )

    parser.add_argument("--db", default=DEFAULT_DB)

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Добавление студента
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--fio", required=True)
    add_parser.add_argument("--birthdate", required=True)
    add_parser.add_argument("--group", required=True)
    add_parser.add_argument("--gpa", type=float, required=True)

    # Вывод списка
    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--sort", choices=["fio", "gpa"])

    # Поиск студента
    find_parser = subparsers.add_parser("find")
    find_parser.add_argument("--q", required=True)

    # Удаление студента
    remove_parser = subparsers.add_parser("remove")
    remove_parser.add_argument("--fio", required=True)

    # Обновление студента
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--fio", required=True)
    update_parser.add_argument("--gpa", type=float)
    update_parser.add_argument("--group")
    update_parser.add_argument("--birthdate")

    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            student = make_student(
                args.fio,
                args.birthdate,
                args.group,
                args.gpa
            )

            add_student(args.db, student)
            print("Добавлен:", format_student(student))

        elif args.command == "list":
            students = list_students(args.db, args.sort)

            if not students:
                print("Список студентов пуст")

            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = find_students(args.db, args.q)

            if not students:
                print("Студенты не найдены")

            for student in students:
                print(format_student(student))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}

            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if args.group is not None:
                fields["group"] = args.group

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                raise ValueError("Не указаны поля для обновления")

            if update_student(args.db, args.fio, **fields):
                print("Обновлён:", args.fio)
            else:
                print("Студент не найден")

    except (ValueError, KeyError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())