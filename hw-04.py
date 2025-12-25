import random
import timeit


# 1) Insertion sort 
def insertion_sort(arr):
    a = arr[:]  
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# 2) Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res


def main():
    sizes = [1000, 2000, 5000]  
    repeats = 5

    for n in sizes:
        data = [random.randint(0, n) for _ in range(n)]

        t_insertion = min(timeit.repeat(lambda: insertion_sort(data), repeat=repeats, number=1))
        t_merge = min(timeit.repeat(lambda: merge_sort(data), repeat=repeats, number=1))
        t_timsort = min(timeit.repeat(lambda: sorted(data), repeat=repeats, number=1))

        print(f"\nn = {n}")
        print(f"insertion_sort: {t_insertion:.6f} s")
        print(f"merge_sort:     {t_merge:.6f} s")
        print(f"timsort(sorted):{t_timsort:.6f} s")


if __name__ == "__main__":
    main()
