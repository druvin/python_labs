import timeit
from collections import deque
from pathlib import Path

from src.lab_04.io_txt_csv import write_csv
from src.lab_10.linked_list import ll_prepend


def bench_queue(n):
    lst = list(range(n))
    q = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: q.popleft(), number=n)

    return t_list, t_deque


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


def main():
    rows = []

    for n in (10_000, 100_000):
        t_list, t_deque = bench_queue(n)

        rows.append((
            "queue",
            n,
            round(t_list * 1000, 3),
            round(t_deque * 1000, 3),
            round(t_list / t_deque, 2)
        ))

        t_list, t_linked = bench_insert(n)

        rows.append((
            "prepend",
            n,
            round(t_list * 1000, 3),
            round(t_linked * 1000, 3),
            round(t_list / t_linked, 2)
        ))

    print(f"{'Операция':<12} {'n':>10} {'list, мс':>12} "
          f"{'deque/ll, мс':>15} {'Во сколько раз':>16}")

    print("-" * 69)

    for operation, n, t_list, t_other, ratio in rows:
        print(f"{operation:<12} {n:>10} {t_list:>12.3f} "
              f"{t_other:>15.3f} {ratio:>16.2f}")

    path = Path("data/lab_10/bench.csv")
    path.parent.mkdir(parents=True, exist_ok=True)

    write_csv(
        rows,
        path,
        header=("operation", "n", "list_ms", "deque_ll_ms", "ratio")
    )

    print("\nРезультаты сохранены:", path)


if __name__ == "__main__":
    main()