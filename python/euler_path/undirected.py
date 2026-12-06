def find_start(edges: list[tuple[int, int]]) -> int | None:
    """Pick the start node for an undirected Euler path, based on degrees.

    Args:
        edges: Undirected edges (u, v). Parallel edges and self-loops are allowed.

    Returns:
        The first case that applies:

        1. None if there are no edges, or the degrees rule out an Euler path.
        2. An odd-degree node, if there are any (there are then exactly 2).
        3. A node with an edge.
    """
    deg = Counter(chain.from_iterable(edges))
    odd = [u for u in deg if deg[u] & 1]
    if len(odd) not in (0, 2):
        return None
    if odd:
        return odd[0]
    if edges:
        return edges[0][0]
    return None


def euler_path(edges: list[tuple[int, int]], start: int) -> list[int]:
    """Find an undirected Euler path from start (Hierholzer's algorithm).

    Assumes the path exists.

    Args:
        edges: Undirected edges (u, v). Not modified.
        start: Start node; must be an odd-degree node if there are any.

    Returns:
        Nodes in path order.
    """
    adj = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    used = [False] * len(edges)

    stack, path = [start], []
    while stack:
        v = stack[-1]
        while adj[v] and used[adj[v][-1][1]]:
            adj[v].pop()
        if adj[v]:
            w, i = adj[v].pop()
            used[i] = True
            stack.append(w)
        else:
            path.append(stack.pop())
    return path[::-1]


def checked_euler_path(edges: list[tuple[int, int]]) -> list[int] | None:
    """Find an undirected Euler path, or return None if none exists.

    Args:
        edges: Undirected edges (u, v). Not modified.

    Returns:
        Nodes in path order, [] if there are no edges, or None if no Euler
        path exists.
    """
    if not edges:
        return []
    start = find_start(edges)
    if start is None:
        return None
    path = euler_path(edges, start)
    return path if len(path) == len(edges) + 1 else None