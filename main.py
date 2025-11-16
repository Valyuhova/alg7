import random
import time


def heapify(arr, n, i, stats):
    largest = i
    stats["asg"] += 1

    left = 2 * i + 1
    right = 2 * i + 2
    stats["asg"] += 2

    if left < n:
        stats["cmp"] += 1
        if arr[left] > arr[largest]:
            largest = left
            stats["asg"] += 1

    if right < n:
        stats["cmp"] += 1
        if arr[right] > arr[largest]:
            largest = right
            stats["asg"] += 1

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        stats["asg"] += 3
        heapify(arr, n, largest, stats)


def build_max_heap(arr, stats):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i, stats)


def heap_sort(arr):
    stats = {"cmp": 0, "asg": 0}
    n = len(arr)

    build_max_heap(arr, stats)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        stats["asg"] += 3

        heapify(arr, i, 0, stats)

    return stats["cmp"], stats["asg"]


def generate_array(n, mode):
    if mode == "random":
        return [random.randint(0, 100000) for _ in range(n)]
    elif mode == "ascending":
        return list(range(n))
    elif mode == "descending":
        return list(range(n, 0, -1))
    else:
        return []


def main():
    sizes = [10, 100, 1000, 5000, 10000]
    modes = ["random", "ascending", "descending"]

    results = []

    for n in sizes:
        for mode in modes:
            arr = generate_array(n, mode)
            data = arr[:]

            start_time = time.perf_counter()
            cmp_count, asg_count = heap_sort(data)
            end_time = time.perf_counter()

            elapsed = end_time - start_time

            results.append({
                "n": n,
                "mode": mode,
                "time": elapsed,
                "cmp": cmp_count,
                "asg": asg_count
            })

    print("РЕЗУЛЬТАТИ ДОСЛІДЖЕННЯ АЛГОРИТМУ СОРТУВАННЯ КУПОЮ\n")
    print(f"{'n':>7} {'тип послідовності':>20} {'час, с':>12} {'порівняння':>15} {'присвоєння':>15}")
    print("-" * 75)

    for res in results:
        mode_name = {
            "random": "випадкова",
            "ascending": "зростаюча",
            "descending": "спадна"
        }[res["mode"]]

        print(f"{res['n']:7d} {mode_name:>20} {res['time']:12.6f} {res['cmp']:15d} {res['asg']:15d}")


if __name__ == "__main__":
    main()