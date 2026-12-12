"""Sorting algorithms with yield-based step tracing."""
from .visual import Snapshot


def _snap(label, arr, active=(), sorted_=(), pivot=(), note=""):
    return Snapshot(label=label, array=list(arr),
                    highlight={"active": list(active), "sorted": list(sorted_),
                               "pivot": list(pivot)}, note=note)


# ---- bubble sort --------------------------------------------------------
def bubble_sort_steps(data):
    a = list(data)
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            yield _snap(f"compare {j},{j+1}", a, active=[j, j + 1],
                        sorted_=range(n - i, n), note=f"{a[j]} vs {a[j+1]}")
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                yield _snap(f"swap {j},{j+1}", a, active=[j, j + 1],
                            sorted_=range(n - i, n))
        yield _snap(f"pass {i} done", a, sorted_=range(n - i - 1, n))
        if not swapped:
            break
    yield _snap("sorted", a, sorted_=range(n))


def bubble_sort(data):
    a = list(data)
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


# ---- selection sort -----------------------------------------------------
def selection_sort_steps(data):
    a = list(data)
    n = len(a)
    for i in range(n):
        best = i
        yield _snap(f"pass {i}: best={a[best]}", a, active=[i], sorted_=range(i))
        for j in range(i + 1, n):
            yield _snap(f"compare {j} vs best", a, active=[best, j], sorted_=range(i))
            if a[j] < a[best]:
                best = j
        if best != i:
            a[i], a[best] = a[best], a[i]
            yield _snap(f"place {a[i]} at {i}", a, active=[i, best], sorted_=range(i + 1))
    yield _snap("sorted", a, sorted_=range(n))


def selection_sort(data):
    a = list(data)
    n = len(a)
    for i in range(n):
        best = i
        for j in range(i + 1, n):
            if a[j] < a[best]:
                best = j
        a[i], a[best] = a[best], a[i]
    return a


# ---- insertion sort -----------------------------------------------------
def insertion_sort_steps(data):
    a = list(data)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        yield _snap(f"take key={key}", a, active=[i], sorted_=range(i))
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
            yield _snap("shift", a, active=[j + 1], sorted_=range(i))
        a[j + 1] = key
        yield _snap(f"insert at {j+1}", a, active=[j + 1], sorted_=range(i + 1))
    yield _snap("sorted", a, sorted_=range(len(a)))


def insertion_sort(data):
    a = list(data)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# ---- merge sort ---------------------------------------------------------
def merge_sort_steps(data):
    """Yield split/merge snapshots; the shared list ``a`` is sorted in place."""
    def rec(a, lo, hi, depth):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        yield _snap(f"split [{lo}:{mid}] [{mid}:{hi}]", a,
                    active=range(lo, hi), note=f"depth {depth}")
        yield from rec(a, lo, mid, depth + 1)
        yield from rec(a, mid, hi, depth + 1)
        left = a[lo:mid]
        right = a[mid:hi]
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
        merged += left[i:] + right[j:]
        a[lo:hi] = merged
        yield _snap(f"merge -> {merged}", a, active=range(lo, hi))
    a = list(data)
    yield from rec(a, 0, len(a), 0)
    yield _snap("sorted", a, sorted_=range(len(a)))


def merge_sort(data):
    if len(data) <= 1:
        return list(data)
    mid = len(data) // 2
    return _merge(merge_sort(data[:mid]), merge_sort(data[mid:]))


def _merge(left, right):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


# ---- quicksort ----------------------------------------------------------
def quicksort_steps(data):
    def rec(a, lo, hi):
        if lo >= hi:
            return
        pivot = a[hi]
        i = lo
        yield _snap(f"pivot={pivot} range[{lo},{hi}]", a, pivot=[hi], active=range(lo, hi + 1))
        for j in range(lo, hi):
            yield _snap(f"compare {a[j]} to pivot", a, active=[j], pivot=[hi])
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi] = a[hi], a[i]
        yield _snap(f"place pivot at {i}", a, active=[i], sorted_=[i])
        yield from rec(a, lo, i - 1)
        yield from rec(a, i + 1, hi)
    a = list(data)
    yield from rec(a, 0, len(a) - 1)
    yield _snap("sorted", a, sorted_=range(len(a)))


def quicksort(data):
    def rec(a, lo, hi):
        if lo >= hi:
            return
        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi] = a[hi], a[i]
        rec(a, lo, i - 1)
        rec(a, i + 1, hi)
    a = list(data)
    rec(a, 0, len(a) - 1)
    return a


# ---- heap sort ----------------------------------------------------------
def heap_sort_steps(data):
    a = list(data)
    n = len(a)
    def sift_down(start, size):
        root = start
        while True:
            child = 2 * root + 1
            if child > size - 1:
                break
            if child + 1 <= size - 1 and a[child] < a[child + 1]:
                child += 1
            if a[root] < a[child]:
                a[root], a[child] = a[child], a[root]
                yield _snap(f"sift {root}<->{child}", a, active=[root, child])
                root = child
            else:
                break
    for start in range(n // 2 - 1, -1, -1):
        yield from sift_down(start, n)
    yield _snap("max-heap built", a)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        yield _snap(f"move max to {end}", a, active=[0, end], sorted_=range(end, n))
        yield from sift_down(0, end)
    yield _snap("sorted", a, sorted_=range(n))


def heap_sort(data):
    a = list(data)
    n = len(a)
    def sift(start, size):
        root = start
        while 2 * root + 1 <= size - 1:
            child = 2 * root + 1
            if child + 1 <= size - 1 and a[child] < a[child + 1]:
                child += 1
            if a[root] < a[child]:
                a[root], a[child] = a[child], a[root]
                root = child
            else:
                break
    for start in range(n // 2 - 1, -1, -1):
        sift(start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift(0, end)
    return a
