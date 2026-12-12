"""Graph algorithms: BFS, DFS, Dijkstra, topological sort — with step tracing."""
import heapq
from collections import defaultdict, deque
from .visual import Snapshot


def bfs_steps(graph, start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        yield Snapshot(f"visit {node}", graph=dict(graph), note=f"queue={list(q)}, visited={sorted(visited)}")
        for nbr in graph.get(node, []):
            if nbr not in visited:
                visited.add(nbr)
                q.append(nbr)
                yield Snapshot(f"enqueue {nbr}", graph=dict(graph), note=f"from {node}")
    yield Snapshot("done", graph=dict(graph), note=f"order={order}")
    return order


def bfs(graph, start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nbr in graph.get(node, []):
            if nbr not in visited:
                visited.add(nbr)
                q.append(nbr)
    return order


def dfs_steps(graph, start):
    visited = set()
    order = []
    def rec(node):
        visited.add(node)
        order.append(node)
        yield Snapshot(f"visit {node}", graph=dict(graph), note=f"visited={sorted(visited)}")
        for nbr in graph.get(node, []):
            if nbr not in visited:
                yield from rec(nbr)
    yield from rec(start)
    yield Snapshot("done", graph=dict(graph), note=f"order={order}")
    return order


def dfs(graph, start):
    visited = set()
    order = []
    def rec(node):
        visited.add(node)
        order.append(node)
        for nbr in graph.get(node, []):
            if nbr not in visited:
                rec(nbr)
    rec(start)
    return order


def dijkstra_steps(graph, start):
    """graph: {node: [(neighbour, weight), ...]}"""
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    done = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in done:
            continue
        done.add(node)
        yield Snapshot(f"settle {node} dist={d}", graph={k: [n for n, _ in v] for k, v in graph.items()},
                       note=f"dist={dist}")
        for nbr, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(nbr, float("inf")):
                dist[nbr] = nd
                heapq.heappush(heap, (nd, nbr))
                yield Snapshot(f"relax {node}->{nbr}={nd}",
                               graph={k: [n for n, _ in v] for k, v in graph.items()},
                               note=f"dist={dist}")
    yield Snapshot("done", graph={k: [n for n, _ in v] for k, v in graph.items()}, note=f"dist={dist}")
    return dist


def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    done = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in done:
            continue
        done.add(node)
        for nbr, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(nbr, float("inf")):
                dist[nbr] = nd
                heapq.heappush(heap, (nd, nbr))
    return dist


def topological_sort_steps(graph):
    """Kahn's algorithm. graph: {node: [dependents]}."""
    indeg = defaultdict(int)
    for node, nbrs in graph.items():
        indeg.setdefault(node, 0)
        for n in nbrs:
            indeg[n] += 1
    q = deque([n for n in graph if indeg[n] == 0])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        yield Snapshot(f"emit {node}", graph=dict(graph), note=f"order={order}")
        for nbr in graph.get(node, []):
            indeg[nbr] -= 1
            if indeg[nbr] == 0:
                q.append(nbr)
                yield Snapshot(f"{nbr} indegree 0", graph=dict(graph))
    if len(order) != len(indeg):
        yield Snapshot("cycle detected", graph=dict(graph), note="graph is not a DAG")
        return None
    yield Snapshot("done", graph=dict(graph), note=f"order={order}")
    return order


def topological_sort(graph):
    indeg = defaultdict(int)
    for node, nbrs in graph.items():
        indeg.setdefault(node, 0)
        for n in nbrs:
            indeg[n] += 1
    q = deque([n for n in graph if indeg[n] == 0])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nbr in graph.get(node, []):
            indeg[nbr] -= 1
            if indeg[nbr] == 0:
                q.append(nbr)
    return order if len(order) == len(indeg) else None
