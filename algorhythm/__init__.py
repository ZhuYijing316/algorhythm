"""algorhythm — classic algorithms with step-by-step ASCII visualisation.

Every algorithm is implemented twice over: a plain function returning the
result, and a *generator* yielding a snapshot object at each meaningful step.
The snapshots feed a renderer that draws ASCII "frames", so you can watch a
sort run, a path being found, or a DP table filling in.

    from algorhythm import bubble_sort, bubble_sort_steps, Visualiser
    result = bubble_sort([5, 2, 9, 1])
    Visualiser.play(bubble_sort_steps([5, 2, 9, 1]), mode="bars")
"""
from .sorting import (bubble_sort, bubble_sort_steps, selection_sort, selection_sort_steps,
                      insertion_sort, insertion_sort_steps, merge_sort, merge_sort_steps,
                      quicksort, quicksort_steps, heap_sort, heap_sort_steps)
from .searching import binary_search, binary_search_steps, linear_search, linear_search_steps
from .graphs import (bfs, bfs_steps, dfs, dfs_steps, dijkstra, dijkstra_steps,
                     topological_sort, topological_sort_steps)
from .dp import (fibonacci, fibonacci_steps, edit_distance, edit_distance_steps,
                 knapsack, knapsack_steps, lcs, lcs_steps)
from .visual import Snapshot, Visualiser, complexity

__all__ = [
    "bubble_sort", "bubble_sort_steps", "selection_sort", "selection_sort_steps",
    "insertion_sort", "insertion_sort_steps", "merge_sort", "merge_sort_steps",
    "quicksort", "quicksort_steps", "heap_sort", "heap_sort_steps",
    "binary_search", "binary_search_steps", "linear_search", "linear_search_steps",
    "bfs", "bfs_steps", "dfs", "dfs_steps", "dijkstra", "dijkstra_steps",
    "topological_sort", "topological_sort_steps",
    "fibonacci", "fibonacci_steps", "edit_distance", "edit_distance_steps",
    "knapsack", "knapsack_steps", "lcs", "lcs_steps",
    "Snapshot", "Visualiser", "complexity",
]
__version__ = "0.1.0"
