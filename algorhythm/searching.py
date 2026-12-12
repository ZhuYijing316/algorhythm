"""Searching algorithms with step tracing."""
from .visual import Snapshot


def linear_search_steps(data, target):
    for i, v in enumerate(data):
        yield Snapshot(f"check index {i}", array=list(data),
                       highlight={"active": [i]}, note=f"{v} == {target}?")
        if v == target:
            yield Snapshot("found", array=list(data), highlight={"sorted": [i]},
                           note=f"found {target} at {i}")
            return i
    yield Snapshot("not found", array=list(data), note=f"{target} absent")
    return -1


def linear_search(data, target):
    for i, v in enumerate(data):
        if v == target:
            return i
    return -1


def binary_search_steps(data, target):
    a = sorted(data)
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        yield Snapshot(f"range [{lo},{hi}] mid={mid}", array=a,
                       highlight={"active": [mid], "pivot": range(lo, hi + 1)},
                       note=f"a[{mid}]={a[mid]}")
        if a[mid] == target:
            yield Snapshot("found", array=a, highlight={"sorted": [mid]},
                           note=f"found at {mid}")
            return mid
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    yield Snapshot("not found", array=a, note=f"{target} absent")
    return -1


def binary_search(data, target):
    a = sorted(data)
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
