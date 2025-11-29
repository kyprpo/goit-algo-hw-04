import random
import timeit
from typing import List, Callable


# ---------- АЛГОРИТМИ СОРТУВАННЯ ----------

def insertion_sort(arr: List[int]) -> List[int]:
    """Сортування вставками (in-place, але повертаємо для зручності)."""
    a = arr[:]  # працюємо з копією, щоб не псувати вхідний список
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j] = a[j - 1]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: List[int]) -> List[int]:
    """Сортування злиттям. Повертає новий відсортований список."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """Допоміжна функція для merge_sort — злиття двох відсортованих списків."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort_builtin(arr: List[int]) -> List[int]:
    """Використовуємо вбудований Timsort через sorted()."""
    return sorted(arr)


# ---------- ГЕНЕРАЦІЯ ДАНИХ ----------

def generate_random_list(size: int) -> List[int]:
    return [random.randint(0, size) for _ in range(size)]


def generate_sorted_list(size: int) -> List[int]:
    return list(range(size))


def generate_reversed_list(size: int) -> List[int]:
    return list(range(size, 0, -1))


# ---------- БЕНЧМАРКИ ----------

def benchmark(sort_func: Callable[[List[int]], List[int]], data: List[int], repeats: int = 5) -> float:
    """
    Вимірюємо середній час виконання sort_func на копії data.
    Використовуємо timeit.timeit з callable.
    """

    def wrapper():
        sort_func(data)

    total_time = timeit.timeit(wrapper, number=repeats)
    return total_time / repeats


def main():
    random.seed(42)

    sizes = [1000, 5000, 10000]

    algorithms = [
        ("Insertion sort", insertion_sort),
        ("Merge sort", merge_sort),
        ("Timsort (sorted)", timsort_builtin),
    ]

    print("Порівняння алгоритмів сортування (час у секундах, менше — краще)\n")

    for size in sizes:
        print(f"=== Розмір списку: {size} ===")

        datasets = {
            "Випадковий": generate_random_list(size),
            "Вже відсортований": generate_sorted_list(size),
            "Обертний порядок": generate_reversed_list(size),
        }

        for data_name, data in datasets.items():
            print(f"\n  Тип даних: {data_name}")
            for algo_name, algo_func in algorithms:
                avg_time = benchmark(algo_func, data, repeats=5)
                print(f"    {algo_name:18}: {avg_time:.6f} с")

        print("\n" + "-" * 40 + "\n")


if __name__ == "__main__":
    main()
