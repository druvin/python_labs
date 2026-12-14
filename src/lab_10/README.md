# Лабораторная работа №10

### Овчаренко Анна Сергеевна
### БИВТ-26-6-2

---

## Задание A. Стек и очередь (structures.py)

### Теоретическая часть

Стек — структура данных, работающая по принципу LIFO
(Last In, First Out): последний добавленный элемент извлекается первым.

Очередь — структура данных, работающая по принципу FIFO
(First In, First Out): первый добавленный элемент извлекается первым.

Для реализации стека используется обычный список list,
для реализации очереди — deque из модуля collections.

### Импортируемые библиотеки

```python
from collections import deque
```

deque — двусторонняя очередь, позволяющая добавлять
и удалять элементы с обоих концов за O(1).

### stack_push

Добавляет элемент в конец списка, который является вершиной стека.

```python
def stack_push(st, item):
    st.append(item)
```

Сложность — O(1) амортизированно.

### stack_pop

Удаляет и возвращает последний элемент списка.
Если стек пуст, вызывает исключение IndexError.

```python
def stack_pop(st):
    if not st:
        raise IndexError("Стек пуст")

    return st.pop()
```

Сложность — O(1) амортизированно.

### stack_peek

Возвращает верхний элемент стека без его удаления.
Если стек пуст, возвращает None.

```python
def stack_peek(st):
    if not st:
        return None

    return st[-1]
```

Сложность — O(1).

### stack_is_empty

Проверяет, является ли стек пустым.

```python
def stack_is_empty(st):
    return len(st) == 0
```

Сложность — O(1).

### queue_enqueue

Добавляет элемент в конец очереди.

```python
def queue_enqueue(q, item):
    q.append(item)
```

Сложность — O(1).

### queue_dequeue

Удаляет и возвращает первый элемент очереди.
При попытке удаления из пустой очереди вызывает IndexError.

```python
def queue_dequeue(q):
    if not q:
        raise IndexError("Очередь пуста")

    return q.popleft()
```

Сложность — O(1).

### queue_peek

Возвращает первый элемент очереди без удаления.
Если очередь пуста, возвращает None.

```python
def queue_peek(q):
    if not q:
        return None

    return q[0]
```

Сложность — O(1).

### queue_is_empty

Проверяет, является ли очередь пустой.

```python
def queue_is_empty(q):
    return len(q) == 0
```

Сложность — O(1).

### is_balanced

Проверяет корректность скобочной последовательности
с использованием стека.

В словаре pairs каждой закрывающей скобке
соответствует открывающая.

При обнаружении открывающей скобки она добавляется в стек.

При обнаружении закрывающей скобки проверяется,
соответствует ли ей последний элемент стека.

Остальные символы строки игнорируются.

```python
def is_balanced(s: str) -> bool:
    st = []

    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in s:
        if char in "([{":
            stack_push(st, char)

        elif char in ")]}":
            if stack_is_empty(st):
                return False

            if stack_pop(st) != pairs[char]:
                return False

    return stack_is_empty(st)
```

Если после обработки строки стек пуст,
скобочная последовательность является корректной.

Примеры:

| Строка | Результат |
|---|---|
| `([]{})` | True |
| `([)]` | False |
| `((` | False |
| `""` (пустая строка) | True |
| `a + (b * c)` | True |

Временная сложность — O(n).

Дополнительная пространственная сложность — O(n).

### Проверка работы программы

Как запустить?

```bash
python -m src.lab_10.structures
```

Что выводит?

![Стек, очередь и проверка скобок](../../images/lab_10/structures.png)

---

## Задание B. Односвязный список (linked_list.py)

### Теоретическая часть

Односвязный список — структура данных, состоящая из узлов,
каждый из которых хранит значение и ссылку на следующий узел.

В отличие от обычного списка, элементы односвязного списка
не имеют прямого доступа по индексу.

Первый узел называется головой списка (head).
Последний узел содержит ссылку None.

Пример представления:

```text
head
 |
 v
[1] -> [2] -> [3] -> None
```

### Node

Класс Node представляет отдельный узел односвязного списка.

Содержит два атрибута:

- value — значение узла;
- next — ссылка на следующий узел.

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

Класс используется только для хранения данных.
Все операции над списком реализованы отдельными функциями.

### ll_from_list

Создаёт односвязный список из обычного списка.

Элементы перебираются в обратном порядке,
чтобы сохранить исходную последовательность при добавлении
новых узлов в начало.

```python
def ll_from_list(values):
    head = None

    for value in reversed(values):
        head = Node(value, head)

    return head
```

Сложность — O(n).

### ll_to_list

Преобразует односвязный список в обычный список.

Переменная cur последовательно перемещается между узлами.
Значение каждого узла добавляется в результирующий список.

```python
def ll_to_list(head):
    result = []
    cur = head

    while cur is not None:
        result.append(cur.value)
        cur = cur.next

    return result
```

Сложность — O(n).

### ll_length

Подсчитывает количество узлов односвязного списка.

```python
def ll_length(head):
    count = 0
    cur = head

    while cur is not None:
        count += 1
        cur = cur.next

    return count
```

Сложность — O(n).

### ll_prepend

Добавляет новый узел в начало списка.

Ссылка next нового узла указывает на предыдущую голову списка.
Функция возвращает новую голову.

```python
def ll_prepend(head, value):
    return Node(value, head)
```

Пример:

```python
head = ll_from_list([1, 2, 3])
head = ll_prepend(head, 0)
```

Результат:

```text
[0] -> [1] -> [2] -> [3] -> None
```

Сложность — O(1).

### ll_append

Добавляет новый узел в конец списка.

Если список пуст, новый узел становится его головой.
В противном случае выполняется обход до последнего узла,
после чего изменяется его ссылка next.

```python
def ll_append(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    cur = head

    while cur.next is not None:
        cur = cur.next

    cur.next = new_node

    return head
```

Сложность — O(n).

### ll_insert

Вставляет новый узел по указанному индексу.

При индексе 0 используется функция ll_prepend.
В остальных случаях выполняется переход к узлу,
предшествующему месту вставки.

Если индекс находится за пределами допустимого диапазона,
вызывается IndexError.

```python
def ll_insert(head, idx, value):
    if idx < 0:
        raise IndexError("Некорректный индекс")

    if idx == 0:
        return ll_prepend(head, value)

    cur = head

    for i in range(idx - 1):
        if cur is None:
            raise IndexError("Некорректный индекс")

        cur = cur.next

    if cur is None:
        raise IndexError("Некорректный индекс")

    new_node = Node(value, cur.next)
    cur.next = new_node

    return head
```

Пример:

```python
head = ll_from_list([1, 2, 3])
head = ll_insert(head, 1, 10)
```

Результат:

```text
[1] -> [10] -> [2] -> [3] -> None
```

Сложность — O(n) в худшем случае.

### ll_remove

Удаляет первое вхождение переданного значения.

Если необходимо удалить первый узел,
функция возвращает следующий узел в качестве новой головы.

В остальных случаях ссылка предыдущего узла изменяется
таким образом, чтобы пропустить удаляемый узел.

Если значение отсутствует, вызывается ValueError.

```python
def ll_remove(head, value):
    if head is None:
        raise ValueError("Значение не найдено")

    if head.value == value:
        return head.next

    cur = head

    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head

        cur = cur.next

    raise ValueError("Значение не найдено")
```

Сложность — O(n) в худшем случае.

### ll_reverse

Разворачивает односвязный список путём изменения ссылок
между существующими узлами.

Используются три переменные:

- prev — предыдущий узел;
- cur — текущий узел;
- nxt — следующий узел.

```python
def ll_reverse(head):
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev
```

После завершения цикла prev содержит новую голову списка.

Новые узлы не создаются, преобразование в обычный список
не выполняется.

До разворота:

```text
[1] -> [2] -> [3] -> None
```

После разворота:

```text
[3] -> [2] -> [1] -> None
```

Временная сложность — O(n).

Дополнительная пространственная сложность — O(1).

### ll_repr

Формирует строковое представление односвязного списка.

```python
def ll_repr(head):
    result = []
    cur = head

    while cur is not None:
        result.append(f"[{cur.value}]")
        cur = cur.next

    result.append("None")

    return " -> ".join(result)
```

Для пустого списка возвращает строку "None".

Сложность — O(n), если считать длину представления
каждого значения ограниченной.

### Проверка работы программы

Как запустить?

```bash
python -m src.lab_10.linked_list
```

Что выводит?

![Операции над односвязным списком](../../images/lab_10/linked_list.png)

---

## Задание C. Сравнение производительности (bench.py)

### Импортируемые функции и библиотеки

- timeit — измерение времени выполнения операций;
- deque — реализация очереди;
- Path — работа с файловыми путями;
- write_csv — сохранение результатов в CSV-файл,
  функция из четвёртой лабораторной работы;
- ll_prepend — добавление узла в начало односвязного списка.

```python
import timeit
from collections import deque
from pathlib import Path

from src.lab_04.io_txt_csv import write_csv
from src.lab_10.linked_list import ll_prepend
```

### bench_queue

Сравнивает время удаления элементов из начала обычного списка
и двусторонней очереди.

```python
def bench_queue(n):
    lst = list(range(n))
    q = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: q.popleft(), number=n)

    return t_list, t_deque
```

Параметр number определяет количество выполнений операции.

### bench_insert

Сравнивает время добавления элементов в начало обычного
и односвязного списков.

```python
def bench_insert(n):
    def insert_list():
        lst = []

        for x in range(n):
            lst.insert(0, x)

        return lst

    def insert_linked_list():
        head = None

        for x in range(n):
            head = ll_prepend(head, x)

        return head

    t_list = timeit.timeit(insert_list, number=1)
    t_linked = timeit.timeit(insert_linked_list, number=1)

    return t_list, t_linked
```

В каждой функции выполняется n операций вставки.

### main

В основной функции выполняются измерения для двух
размеров входных данных:

- 10 000 элементов;
- 100 000 элементов.

Полученное время переводится из секунд в миллисекунды
путём умножения на 1000.

Отношение времени выполнения вычисляется делением
времени обычного списка на время альтернативной структуры.

### Сохранение результатов

Результаты записываются в файл data/lab_10/bench.csv
с использованием функции write_csv.

```python
path = Path("data/lab_10/bench.csv")
path.parent.mkdir(parents=True, exist_ok=True)

write_csv(
    rows,
    path,
    header=("operation", "n", "list_ms", "deque_ll_ms", "ratio")
)
```

### Проверка работы программы

Как запустить?

```bash
python -m src.lab_10.bench
```

Что выводит?

![Результаты измерений](../../images/lab_10/bench.png)

### Сравнение сложности операций

| Операция | list | deque | Односвязный список |
|---|---|---|---|
| Доступ по индексу | O(1) | O(n) | O(n) |
| Добавление в начало | O(n) | O(1) | O(1) |
| Добавление в конец | O(1)* | O(1) | O(n) |
| Удаление первого элемента | O(n) | O(1) | O(1) |
| Поиск элемента | O(n) | O(n) | O(n) |
| Определение длины | O(1) | O(1) | O(n) |

\* Амортизированная сложность.

### Выводы по результатам измерений

При использовании list.pop(0) после удаления первого элемента
происходит сдвиг всех оставшихся элементов списка.
Сложность одной операции составляет O(n),
а удаления всех элементов — O(n²).
Метод deque.popleft() не требует сдвига элементов,
поэтому сложность одной операции составляет O(1),
а обработки всей очереди — O(n).

При вставке элемента в начало обычного списка с помощью
list.insert(0, x) также происходит сдвиг существующих элементов.
При использовании ll_prepend создаётся новый узел,
ссылка которого указывает на предыдущую голову списка.
Количество действий не зависит от длины списка.
Поэтому выполнение n вставок в обычный список имеет
сложность O(n²), а в односвязный список — O(n).

---

## Вывод

В ходе лабораторной работы были реализованы стек, очередь
и односвязный список, изучены особенности работы с ними,
а также проведено сравнение производительности различных
структур данных.

Выбор структуры данных зависит от выполняемых операций
и их вычислительной сложности.