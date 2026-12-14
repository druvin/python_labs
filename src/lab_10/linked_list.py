class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    """Создаёт односвязный список из обычного списка."""
    head = None

    for value in reversed(values):
        head = Node(value, head)

    return head


def ll_to_list(head):
    """Преобразует односвязный список в обычный."""
    result = []
    cur = head

    while cur is not None:
        result.append(cur.value)
        cur = cur.next

    return result


def ll_length(head):
    """Возвращает количество узлов."""
    count = 0
    cur = head

    while cur is not None:
        count += 1
        cur = cur.next

    return count


def ll_prepend(head, value):
    """Добавляет элемент в начало списка."""
    return Node(value, head)


def ll_append(head, value):
    """Добавляет элемент в конец списка."""
    new_node = Node(value)

    if head is None:
        return new_node

    cur = head

    while cur.next is not None:
        cur = cur.next

    cur.next = new_node

    return head


def ll_insert(head, idx: int, value):
    """Вставляет элемент по индексу."""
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


def ll_remove(head, value):
    """Удаляет первое вхождение значения.
    Если значение отсутствует, вызывает ValueError.
    """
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


def ll_reverse(head):
    """Разворачивает список на месте."""
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head):
    """Возвращает строковое представление списка."""
    result = []
    cur = head

    while cur is not None:
        result.append(f"[{cur.value}]")
        cur = cur.next

    result.append("None")

    return " -> ".join(result)


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])

    print("Исходный список:", ll_repr(head))
    print("Обычный список:", ll_to_list(head))
    print("Длина:", ll_length(head))

    head = ll_prepend(head, 0)
    print("Добавление в начало:", ll_repr(head))

    head = ll_append(head, 4)
    print("Добавление в конец:", ll_repr(head))

    head = ll_insert(head, 2, 10)
    print("Вставка по индексу:", ll_repr(head))

    head = ll_remove(head, 10)
    print("Удаление элемента:", ll_repr(head))

    print("\nДо разворота:", ll_repr(head))

    head = ll_reverse(head)

    print("После разворота:", ll_repr(head))