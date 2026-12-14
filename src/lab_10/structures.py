from collections import deque


def stack_push(st, item):
    """Добавляет элемент на вершину стека."""
    st.append(item)


def stack_pop(st):
    """Удаляет и возвращает верхний элемент стека."""
    if not st:
        raise IndexError("Стек пуст")

    return st.pop()


def stack_peek(st):
    """Возвращает верхний элемент. Если стек пуст — None."""
    if not st:
        return None

    return st[-1]


def stack_is_empty(st):
    """Проверяет, пуст ли стек."""
    return len(st) == 0


def queue_enqueue(q, item):
    """Добавляет элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q):
    """Удаляет и возвращает первый элемент очереди."""
    if not q:
        raise IndexError("Очередь пуста")

    return q.popleft()


def queue_peek(q):
    """Возвращает первый элемент. Если очередь пуста — None."""
    if not q:
        return None

    return q[0]


def queue_is_empty(q):
    """Проверяет, пуста ли очередь."""
    return len(q) == 0


def is_balanced(s: str) -> bool:
    """Проверяет правильность скобочной последовательности."""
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


if __name__ == "__main__":
    print("Стек:")

    st = []

    stack_push(st, 10)
    stack_push(st, 20)
    stack_push(st, 30)

    print("Содержимое:", st)
    print("Верхний элемент:", stack_peek(st))
    print("Удалённый элемент:", stack_pop(st))
    print("Содержимое после удаления:", st)
    print("Стек пуст:", stack_is_empty(st))

    print("\nОчередь:")

    q = deque()

    queue_enqueue(q, 10)
    queue_enqueue(q, 20)
    queue_enqueue(q, 30)

    print("Содержимое:", list(q))
    print("Первый элемент:", queue_peek(q))
    print("Удалённый элемент:", queue_dequeue(q))
    print("Содержимое после удаления:", list(q))
    print("Очередь пуста:", queue_is_empty(q))

    print("\nПроверка скобок:")

    examples = ["([]{})", "([)]", "((", "", "a + (b * c)"]

    for example in examples:
        print(repr(example), "->", is_balanced(example))