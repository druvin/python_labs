
# Лабораторная работа №9

### Овчаренко Анна Сергеевна
### БИВТ-26-6-2

---

## Задание A. Хранилище данных и CRUD-операции (group.py)

В качестве хранилища данных студентов используется CSV-файл.

CRUD представляет собой набор основных операций над данными:

| Операция | Назначение |
|---|---|
| Create | Добавление записи |
| Read | Чтение и поиск записей |
| Update | Изменение записи |
| Delete | Удаление записи |

### Импортируемые функции и библиотеки

- csv — библиотека для чтения и записи CSV-файлов.
- Path из pathlib — используется для работы с путями и создания директорий.
- STUDENT_FIELDS — кортеж допустимых полей записи студента.
- student_from_dict — восстановление и валидация записи студента.
- validate_student — проверка корректности записи.

```python
import csv
from pathlib import Path

from src.lab_08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student
)
```

### ensure_storage

Проверяет существование CSV-файла. Если файл отсутствует, создаёт необходимые директории и записывает строку-заголовок.

```python
def ensure_storage(path):
    path = Path(path)

    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
            writer.writeheader()
```

### load_students

Считывает записи студентов из CSV-файла с помощью DictReader. Проверяет заголовок и количество полей в каждой строке.

Каждая запись проходит валидацию и преобразование с помощью student_from_dict из восьмой лабораторной работы.

```python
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
```

### save_students

Получает список студентов и путь к файлу. Проверяет корректность записей и полностью перезаписывает CSV-файл с помощью DictWriter.

```python
def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    for student in students:
        validate_student(student)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)

        writer.writeheader()
        writer.writerows(students)
```

### add_student

Проверяет корректность новой записи, загружает существующих студентов, добавляет нового студента в конец списка и сохраняет данные.

```python
def add_student(path, student):
    validate_student(student)

    students = load_students(path)
    students.append(student)

    save_students(path, students)
```

### list_students

Возвращает список студентов. Если передан параметр sort_by, выполняет сортировку по ФИО или среднему баллу.

При передаче недопустимого параметра вызывает ValueError.

```python
def list_students(path, sort_by=None):
    students = load_students(path)

    if sort_by is None:
        return students

    if sort_by not in ("fio", "gpa"):
        raise ValueError("Сортировка возможна только по fio или gpa")

    return sorted(students, key=lambda s: s[sort_by])
```

### find_students

Последовательно перебирает записи студентов и проверяет наличие заданной подстроки в ФИО. Метод casefold позволяет выполнять поиск без учёта регистра.

Возвращает список найденных записей.

```python
def find_students(path, substr):
    students = load_students(path)
    result = []

    for student in students:
        if substr.casefold() in student["fio"].casefold():
            result.append(student)

    return result
```

### remove_student

Удаляет все записи, ФИО которых полностью совпадает с переданным значением.

Формирует новый список без удалённых студентов и сохраняет его в CSV-файл.

Возвращает количество удалённых записей.

```python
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
```

### update_student

Находит первую запись с указанным ФИО и обновляет переданные поля.

Перед изменением проверяет допустимость названий полей. Создаёт копию записи, изменяет необходимые значения и выполняет валидацию результата.

Возвращает True при успешном обновлении и False, если студент не найден.

```python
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
```

---

## Задание B. Консольный интерфейс (cli_students.py)

### Импортируемые функции и библиотеки

- argparse — используется для обработки аргументов командной строки.
- sys — необходим для вывода ошибок в stderr и передачи кода завершения программы.
- make_student — создание и валидация записи студента.
- format_student — форматированный вывод информации о студенте.
- Функции из group.py — выполнение CRUD-операций.

```python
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
```

### Настройка argparse

Создаётся основной парсер и общий параметр --db, определяющий путь к CSV-хранилищу.

```python
DEFAULT_DB = "data/lab_09/students.csv"

parser = argparse.ArgumentParser(
    description="Управление списком студентов"
)

parser.add_argument("--db", default=DEFAULT_DB)

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)
```

Реализованы пять подкоманд:

| Подкоманда | Аргументы | Назначение |
|---|---|---|
| add | --fio, --birthdate, --group, --gpa | Добавление студента |
| list | --sort | Вывод списка |
| find | --q | Поиск студента |
| remove | --fio | Удаление студента |
| update | --fio, --gpa, --group, --birthdate | Изменение записи |

Параметр required=True делает аргумент обязательным.

Параметр type=float преобразует строковое значение среднего балла в вещественное число.

Параметр choices ограничивает допустимые значения аргумента сортировки.

### main

В основной функции выполняется обработка аргументов командной строки, вызов соответствующих функций из group.py и вывод результата.

```python
args = parser.parse_args(argv)
```

При обновлении записи формируется словарь fields, содержащий только переданные пользователем поля.

```python
fields = {}

if args.gpa is not None:
    fields["gpa"] = args.gpa

if args.group is not None:
    fields["group"] = args.group

if args.birthdate is not None:
    fields["birthdate"] = args.birthdate
```

Словарь передаётся в функцию update_student с помощью распаковки **fields.

### Обработка ошибок

Ошибки валидации, неизвестных полей и работы с файловой системой перехватываются с помощью try/except.

```python
except (ValueError, KeyError, OSError) as error:
    print(f"Ошибка: {error}", file=sys.stderr)
    return 1
```

При успешном выполнении программа возвращает код 0, при обработанной ошибке — код 1.

```python
if __name__ == "__main__":
    sys.exit(main())
```

---

## Проверка работы программы

### Исходное содержимое students.csv

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-09-20,БИВТ-26-6-2,4.3
Петрова Анна Сергеевна,2008-02-20,БИВТ-26-6-2,5.0
```

### Добавление студента

Как запустить?

```bash
python -m src.lab_09.cli_students add --fio "Сидоров Максим Олегович" --birthdate 2007-10-12 --group "БИВТ-26-6-1" --gpa 3.9
```

Что выводит?

![Добавление студента](../../images/lab_09/add.png)

### Вывод и сортировка списка студентов

Как запустить?

```bash
python -m src.lab_09.cli_students list
python -m src.lab_09.cli_students list --sort fio
python -m src.lab_09.cli_students list --sort gpa
```

Что выводит?

![Вывод и сортировка](../../images/lab_09/list.png)

### Поиск студента

Как запустить?

```bash
python -m src.lab_09.cli_students find --q иванов
```

Что выводит?

![Поиск студента](../../images/lab_09/find.png)

Поиск осуществляется без учёта регистра.

### Обновление записи

Как запустить?

```bash
python -m src.lab_09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.9
python -m src.lab_09.cli_students find --q иванов
```

Что выводит?

![Обновление записи](../../images/lab_09/update.png)

Средний балл студента изменён с 4.3 на 4.9.

### Удаление записи

Как запустить?

```bash
python -m src.lab_09.cli_students remove --fio "Сидоров Максим Олегович"
python -m src.lab_09.cli_students list
```

Что выводит?

![Удаление записи](../../images/lab_09/remove.png)

### Проверка некорректных данных

Проверяется добавление студента с недопустимым средним баллом и несуществующей датой рождения.

```bash
python -m src.lab_09.cli_students add --fio "Смирнова Мария Олеговна" --birthdate 2007-05-14 --group "БИВТ-26-6-2" --gpa 7

python -m src.lab_09.cli_students add --fio "Смирнова Мария Олеговна" --birthdate 2007-02-30 --group "БИВТ-26-6-2" --gpa 4.5
```

Что выводит?

![Обработка ошибок](../../images/lab_09/errors.png)

Некорректные записи не добавляются в CSV-файл.

---

## Итоговое содержимое CSV-файла

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-09-20,БИВТ-26-6-2,4.9
Петрова Анна Сергеевна,2008-02-20,БИВТ-26-6-2,5.0
```

![Итоговый CSV-файл](../../images/lab_09/csv.png)

---

## Вывод

В ходе выполнения лабораторной работы было реализовано файловое хранилище студентов на основе CSV. Разработаны функции добавления, чтения, поиска, обновления и удаления записей. Реализован консольный интерфейс с использованием argparse, а также валидация данных с помощью функций из предыдущей лабораторной работы.