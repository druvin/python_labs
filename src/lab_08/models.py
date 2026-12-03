from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def _check_string(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field}: ожидалась строка")

    if not value.strip():
        raise ValueError(f"{field}: строка не должна быть пустой")


def _check_birthdate(birthdate):
    _check_string(birthdate, "birthdate")

    try:
        born = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("birthdate: некорректная дата")

    if born.isoformat() != birthdate:
        raise ValueError("birthdate: нужен формат YYYY-MM-DD")

    if born > date.today():
        raise ValueError("birthdate: дата находится в будущем")


def _check_gpa(gpa):
    if type(gpa) not in (int, float):
        raise ValueError("gpa: ожидалось число")

    if not 0 <= gpa <= 5:
        raise ValueError("gpa: число должно быть от 0 до 5")


def make_student(fio, birthdate, group, gpa):
    _check_string(fio, "fio")
    _check_birthdate(birthdate)
    _check_string(group, "group")
    _check_gpa(gpa)

    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa)
    }


def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("Запись должна быть словарём")

    if set(rec) != set(STUDENT_FIELDS):
        missing = set(STUDENT_FIELDS) - set(rec)
        extra = set(rec) - set(STUDENT_FIELDS)

        raise ValueError(
            f"Отсутствуют поля: {missing}; лишние поля: {extra}"
        )

    _check_string(rec["fio"], "fio")
    _check_birthdate(rec["birthdate"])
    _check_string(rec["group"], "group")
    _check_gpa(rec["gpa"])


def student_age(rec, today=None):
    born = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()

    age = today.year - born.year

    if (today.month, today.day) < (born.month, born.day):
        age -= 1

    return age


def _years_word(age):
    if 11 <= age % 100 <= 14:
        return "лет"

    if age % 10 == 1:
        return "год"

    if 2 <= age % 10 <= 4:
        return "года"

    return "лет"


def format_student(rec):
    parts = rec["fio"].split()
    name = parts[0]

    if len(parts) > 1:
        name += " "

        for part in parts[1:3]:
            name += part[0].upper() + "."

    age = student_age(rec)

    return f"{name} ({rec['group']}), {age} {_years_word(age)}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    if not isinstance(d, dict):
        raise ValueError("Ожидался словарь")

    for field in STUDENT_FIELDS:
        if field not in d:
            raise ValueError(f"Отсутствует поле {field}")

    gpa = d["gpa"]

    if isinstance(gpa, str):
        try:
            gpa = float(gpa)
        except ValueError:
            raise ValueError("gpa: невозможно преобразовать в число")

    return make_student(
        d["fio"],
        d["birthdate"],
        d["group"],
        gpa
    )


def main():
    student = make_student(
        "Иванов Иван Иванович",
        "2007-09-20",
        "БИВТ-26-6-2",
        4.3
    )

    print("Создан студент:", student)

    validate_student(student)
    print("Валидация пройдена")

    print("Форматирование:", format_student(student))

    print("Возраст до дня рождения:",
          student_age(student, date(2026, 9, 19)))

    print("Возраст в день рождения:",
          student_age(student, date(2026, 9, 20)))

    copy = student_to_dict(student)

    print("Копия равна оригиналу:", copy == student)
    print("Это тот же словарь:", copy is student)

    print("Восстановленная запись:", student_from_dict(copy))


if __name__ == "__main__":
    main()