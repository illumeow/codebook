def find_start(adj: list[list[int]], n: int) -> int | None:
    """Pick the start vertex for an Euler path.

    Args:
        adj: adj[u] lists the targets of u's out-edges.
        n: Number of nodes, labeled 0..n-1.

    Returns:
        The first case that applies:

        1. None if n = 0 or the degrees rule out an Euler path.
        2. The node with out - in = 1, if there is one.
        3. The first node with an out-edge.
        4. 0, if there are no edges.
    """
    if n == 0:
        return None
    in_deg = [0] * n
    for u in range(n):
        for v in adj[u]:
            in_deg[v] += 1

    start = None
    for u in range(n):
        d = len(adj[u]) - in_deg[u]
        if d == 1:
            if start is not None:
                return None
            start = u
        elif d != 0 and d != -1:
            return None

    if start is not None:
        return start
    return next((u for u in range(n) if adj[u]), 0)


def euler_path(adj: list[list[int]], start: int) -> list[int]:
    """Find an Euler path from start (Hierholzer's algorithm).

    Assumes the path exists.

    Args:
        adj: adj[u] lists the targets of u's out-edges. Will be cleared.
        start: Start node; must be the node with out - in = 1 if there is one.

    Returns:
        Nodes in path order.
    """
    stack, path = [start], []
    while stack:
        v = stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            path.append(stack.pop())
    return path[::-1]


def checked_euler_path(adj: list[list[int]], n: int) -> list[int] | None:
    """Find an Euler path, or return None if none exists.

    Args:
        adj: adj[u] lists the targets of u's out-edges. Will be cleared if path exists.
        n: Number of nodes, labeled 0..n-1.

    Returns:
        Nodes in path order, or None if no Euler path exists.
    """
    start = find_start(adj, n)
    if start is None:
        return None
    path = euler_path(adj, start)
    return None if any(adj) else path
