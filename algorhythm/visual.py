"""Snapshot data model, ASCII renderer and complexity metadata."""
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional


@dataclass
class Snapshot:
    """One visualisable step of an algorithm."""
    label: str
    array: Optional[list] = None
    highlight: dict = field(default_factory=dict)  # role -> list of indices/values
    table: Optional[list] = None                    # 2-D list for DP
    graph: Optional[dict] = None                    # adjacency for graph algos
    note: str = ""

    def __repr__(self):
        return f"Snapshot({self.label!r}, note={self.note!r})"


class Visualiser:
    """Render a stream of :class:`Snapshot` objects as ASCII frames."""

    def __init__(self, width=48, max_frames=None):
        self.width = width
        self.max_frames = max_frames

    @staticmethod
    def bars(values, highlight=None, width=40):
        if not values:
            return "(empty)"
        hi = highlight or {}
        active = set(hi.get("active", []))
        sorted_set = set(hi.get("sorted", []))
        pivot = set(hi.get("pivot", []))
        lo = min(values)
        span = max(values) - lo or 1
        lines = []
        for i, v in enumerate(values):
            n = max(1, round((v - lo) / span * width))
            mark = "@" if i in active else ("P" if i in pivot else
                   ("#" if i in sorted_set else "="))
            lines.append(f"{i:>3} {mark} {mark * n} {v}")
        return "\n".join(lines)

    @staticmethod
    def table(rows, highlight_cells=None):
        if not rows:
            return "(empty table)"
        widths = [max(len(str(r[i])) for r in rows) for i in range(len(rows[0]))]
        out = []
        for ri, row in enumerate(rows):
            cells = []
            for ci, val in enumerate(row):
                s = str(val).rjust(widths[ci])
                if highlight_cells and (ri, ci) in highlight_cells:
                    s = f"[{s}]"
                else:
                    s = f" {s} "
                cells.append(s)
            out.append(" ".join(cells))
        return "\n".join(out)

    @staticmethod
    def text(snap):
        if snap.graph is not None:
            lines = [f"  {node} -> {', '.join(map(str, nbrs))}"
                     for node, nbrs in snap.graph.items()]
            return "\n".join(lines) or "(empty graph)"
        return snap.note or ""

    def frames(self, steps):
        for i, snap in enumerate(steps):
            if self.max_frames is not None and i >= self.max_frames:
                break
            yield self.render(snap)

    def render(self, snap):
        parts = [f"--- {snap.label} ---"]
        if snap.array is not None:
            parts.append(self.bars(snap.array, snap.highlight))
        if snap.table is not None:
            parts.append(self.table(snap.table))
        if snap.graph is not None:
            parts.append(self.text(snap))
        if snap.note and snap.array is None and snap.table is None and snap.graph is None:
            parts.append(snap.note)
        return "\n".join(parts)

    def play(self, steps, mode="bars"):
        """Yield formatted frames; ``mode`` kept for API compatibility."""
        return self.frames(steps)

    @classmethod
    def demo(cls, steps, limit=8):
        v = cls()
        return "\n\n".join(list(v.frames(steps))[:limit])


COMPLEXITY = {
    "bubble_sort": ("O(n^2)", "O(1)", "stable"),
    "selection_sort": ("O(n^2)", "O(1)", "unstable"),
    "insertion_sort": ("O(n^2)", "O(1)", "stable"),
    "merge_sort": ("O(n log n)", "O(n)", "stable"),
    "quicksort": ("O(n log n) avg, O(n^2) worst", "O(log n)", "unstable"),
    "heap_sort": ("O(n log n)", "O(1)", "unstable"),
    "binary_search": ("O(log n)", "O(1)", "-"),
    "bfs": ("O(V + E)", "O(V)", "-"),
    "dfs": ("O(V + E)", "O(V)", "-"),
    "dijkstra": ("O((V + E) log V)", "O(V)", "-"),
    "edit_distance": ("O(m*n)", "O(m*n)", "-"),
    "knapsack": ("O(n*W)", "O(W)", "-"),
    "lcs": ("O(m*n)", "O(m*n)", "-"),
}


def complexity(name):
    """Return (time, space, stability) metadata for a named algorithm."""
    if name not in COMPLEXITY:
        raise KeyError(f"unknown algorithm: {name}")
    return COMPLEXITY[name]
