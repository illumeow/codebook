def find_start(adj: dict[int, list[int]]) -> int | None:
    """Pick the start node for an Euler path, based on degrees.

    Args:
        adj: adj[u] lists the targets of u's out-edges. Nodes with no
            out-edges may be missing as keys.

    Returns:
        The first case that applies:

        1. None if adj is empty or the degrees rule out an Euler path.
        2. The node with out - in = 1, if there is one.
        3. The first key with an out-edge.
        4. The first key, if there are no edges.
    """
    in_deg = Counter(v for vs in adj.values() for v in vs)
    start = None
    for u in adj.keys() | in_deg.keys():
        d = len(adj.get(u, ())) - in_deg[u]
        if d == 1:
            if start is not None:
                return None
            start = u
        elif d != 0 and d != -1:
            return None
    if start is not None:
        return start
    return next((u for u in adj if adj[u]), next(iter(adj), None))

def euler_path(adj: dict[int, list[int]], start: int) -> list[int]:
    """Find an Euler path from start (Hierholzer's algorithm).

    Assumes the path exists.

    Args:
        adj: adj[u] lists the targets of u's out-edges. Will be cleared. 
            Nodes with no out-edges may be missing as keys.
        start: Start node; must be the node with out - in = 1 if there is one.

    Returns:
        Nodes in path order.
    """
    stack, path = [start], []
    while stack:
        v = stack[-1]
        if adj.get(v):
            stack.append(adj[v].pop())
        else:
            path.append(stack.pop())
    return path[::-1]

def checked_euler_path(adj: dict[int, list[int]]) -> list[int] | None:
    """Find an Euler path, or return None if none exists.

    Args:
        adj: adj[u] lists the targets of u's out-edges. Will be cleared.

    Returns:
        Nodes in path order, or None if no Euler path exists.
    """
    start = find_start(adj)
    if start is None:
        return None
    path = euler_path(adj, start)
    return None if any(adj.values()) else path
