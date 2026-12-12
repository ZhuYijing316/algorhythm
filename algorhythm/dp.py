"""Dynamic-programming algorithms with table-filling step tracing."""
from .visual import Snapshot


def fibonacci_steps(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    dp = [0, 1] + [0] * max(0, n - 1)
    yield Snapshot("init", table=[dp[:i + 1] for i in range(min(2, n + 1))], note=f"dp={dp}")
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        yield Snapshot(f"dp[{i}]={dp[i]}", table=[dp[:i + 1]], note=f"dp={dp[:i+1]}")
    yield Snapshot("done", table=[dp[:n + 1]], note=f"F({n})={dp[n]}")
    return dp[n]


def fibonacci(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def edit_distance_steps(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    yield Snapshot("init", table=[row[:] for row in dp])
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
            yield Snapshot(f"dp[{i}][{j}]={dp[i][j]}", table=[row[:] for row in dp],
                           note=f"{a[:i]} vs {b[:j]}")
    yield Snapshot("done", table=[row[:] for row in dp], note=f"distance={dp[m][n]}")
    return dp[m][n]


def edit_distance(a, b):
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
        prev = cur
    return prev[n]


def knapsack_steps(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    yield Snapshot("init", table=[row[:] for row in dp])
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
            yield Snapshot(f"item{i} cap{c} -> {dp[i][c]}", table=[row[:] for row in dp])
    yield Snapshot("done", table=[row[:] for row in dp], note=f"max={dp[n][capacity]}")
    return dp[n][capacity]


def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        w, v = weights[i], values[i]
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def lcs_steps(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    yield Snapshot("init", table=[row[:] for row in dp])
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
            yield Snapshot(f"dp[{i}][{j}]={dp[i][j]}", table=[row[:] for row in dp])
    # reconstruct
    i, j, chars = m, n, []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            chars.append(a[i - 1]); i -= 1; j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    seq = "".join(reversed(chars))
    yield Snapshot("done", table=[row[:] for row in dp], note=f"LCS={seq!r} len={dp[m][n]}")
    return dp[m][n]


def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]
