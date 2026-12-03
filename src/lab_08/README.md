
# Лабораторная работа №8

### Овчаренко Анна Сергеевна
### БИВТ-26-6-2

---

## Задание A. Модель данных Student (models.py)

Запись Student представляет собой словарь с фиксированным набором ключей.

```python
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
```

| Поле | Тип данных | Описание |
|---|---|---|
| fio | str | ФИО студента |
| birthdate | str | Дата рождения в формате YYYY-MM-DD |
| group | str | Учебная группа |
| gpa | float | Средний балл от 0 до 5 |

### Импортируемые библиотеки

- date из datetime — необходим для проверки существования даты, сравнения дат и вычисления возраста.

### _check_string

Проверяет, является ли переданное значение строкой и не является ли она пустой после удаления пробелов по краям. Используется для проверки ФИО, группы и даты рождения.

```python
def _check_string(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field}: ожидалась строка")

    if not value.strip():
        raise ValueError(f"{field}: строка не должна быть пустой")
```

### _check_birthdate

Проверяет тип и формат даты рождения, её существование и отсутствие даты в будущем.

```python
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
```

### _check_gpa

Проверяет, является ли средний балл целым или вещественным числом и входит ли он в диапазон от 0 до 5. Значения типа bool не допускаются.

```python
def _check_gpa(gpa):
    if type(gpa) not in (int, float):
        raise ValueError("gpa: ожидалось число")

    if not 0 <= gpa <= 5:
        raise ValueError("gpa: число должно быть от 0 до 5")
```

### make_student

Создаёт новую запись студента. Предварительно проверяет все поля, удаляет лишние пробелы по краям ФИО и группы, приводит средний балл к float.

```python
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
```

### validate_student

Проверяет готовую запись студента. Сравнивает набор ключей словаря с STUDENT_FIELDS, после чего проверяет значения каждого поля. При наличии ошибки вызывает ValueError.

```python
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
```

### student_age

Вычисляет количество полных лет студента на заданную дату. Если день рождения в текущем году ещё не наступил, из разности годов вычитается единица. По умолчанию используется сегодняшняя дата.

```python
def student_age(rec, today=None):
    born = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()

    age = today.year - born.year

    if (today.month, today.day) < (born.month, born.day):
        age -= 1

    return age
```

### _years_word

Вспомогательная функция для правильного склонения слова «год» в зависимости от возраста студента.

```python
def _years_word(age):
    if 11 <= age % 100 <= 14:
        return "лет"

    if age % 10 == 1:
        return "год"

    if 2 <= age % 10 <= 4:
        return "года"

    return "лет"
```

### format_student

Формирует строку с фамилией, инициалами, группой, возрастом и средним баллом студента. GPA выводится с двумя знаками после запятой.

```python
def format_student(rec):
    parts = rec["fio"].split()
    name = parts[0]

    if len(parts) > 1:
        name += " "

        for part in parts[1:3]:
            name += part[0].upper() + "."

    age = student_age(rec)

    return f"{name} ({rec['group']}), {age} {_years_word(age)}, GPA {rec['gpa']:.2f}"
```

### student_to_dict

Проверяет запись студента и возвращает её копию для дальнейшей сериализации. Исходный словарь не изменяется.

```python
def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()
```

### student_from_dict

Восстанавливает запись студента из словаря. Проверяет наличие обязательных ключей, преобразует строковое представление GPA в число при необходимости и вызывает make_student для валидации. Лишние поля исходного словаря не переносятся в новую запись.

```python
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
```

### main

Проверяет создание и валидацию записи, форматированный вывод, вычисление возраста до и после наступления дня рождения, создание копии словаря и восстановление записи.

Как запустить?

```bash
python -m src.lab_08.models
```

Что выводит?

![Результат работы models.py](../../images/lab_08/models.png)

---

## Задание B. Сериализация и десериализация (serialize.py)

### Импортируемые функции и библиотеки

- json — необходим для чтения и записи JSON-файлов.
- Path из pathlib — используется для работы с путями и создания директорий.
- student_to_dict — возвращает проверенную копию записи.
- student_from_dict — восстанавливает запись студента из словаря.
- format_student — формирует строку для вывода информации о студенте.

### students_to_json

Получает список студентов и путь к файлу. Проверяет каждую запись с помощью student_to_dict и сохраняет список в JSON-файл.

```python
def students_to_json(students, path):
    data = []

    for student in students:
        data.append(student_to_dict(student))

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
```

### students_from_json

Считывает JSON-файл, проверяет, что полученные данные являются списком, и восстанавливает записи студентов с помощью student_from_dict.

```python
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
```

### Политика обработки некорректных записей

Выбрана политика skip. При возникновении ValueError некорректная запись пропускается, а информация об ошибке сохраняется в списке errors.

После обработки всех записей в терминале выводится количество пропущенных записей и причины ошибок. Функция возвращает список корректных студентов.

Если сам JSON-файл имеет неправильный синтаксис, чтение прекращается с исключением.

### main

Выполняет чтение корректного JSON-файла, вывод информации о студентах, сохранение записей в новый файл и проверку совпадения данных после повторного чтения. Также демонстрирует обработку некорректных записей.

Как запустить?

```bash
python -m src.lab_08.serialize
```

Что выводит?

![Результат сериализации](../../images/lab_08/serialize.png)

---

## JSON до и после преобразования

### До преобразования (students_input.json)

```json
[
  {
    "fio": "  Иванов Иван Иванович  ",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-2",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2008-02-20",
    "group": "БИВТ-26-6-2",
    "gpa": 5
  }
]
```

### После преобразования (students_output.json)

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-2",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2008-02-20",
    "group": "БИВТ-26-6-2",
    "gpa": 5.0
  }
]
```

В результате преобразования удалены лишние пробелы в ФИО первого студента и средний балл второго студента приведён к типу float.

---

## Проверка некорректных записей (students_bad.json)

В файле содержатся три записи: корректная запись, запись с несуществующей датой рождения и запись со средним баллом, выходящим за допустимый диапазон.

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-2",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2008-02-30",
    "group": "БИВТ-26-6-2",
    "gpa": 4.8
  },
  {
    "fio": "Сидоров Максим Олегович",
    "birthdate": "2007-10-12",
    "group": "БИВТ-26-6-1",
    "gpa": 7
  }
]
```

Результат обработки:

![Обработка некорректных записей](../../images/lab_08/errors.png)

Некорректные записи пропускаются. В результате чтения получена одна валидная запись.

---

## Вывод

В ходе выполнения лабораторной работы была реализована модель данных студента без использования классов, разработаны функции создания, валидации и форматирования записей, вычисления возраста, а также сериализации и десериализации данных в формате JSON. Реализована обработка некорректных записей с использованием политики skip.
