import heapq

INF = float("inf")


def _path(prev, src, dst):
    if dst not in prev and dst != src:
        return []
    path, cur = [], dst
    while cur is not None:
        path.append(cur)
        cur = prev.get(cur)
    return path[::-1]


def dijkstra(graph, src, dst=None):
    """O((V+E) log V) with a binary heap. Non-negative weights only."""
    dist = {n: INF for n in graph.nodes}
    prev = {src: None}
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if u == dst:
            break
        for v, w in graph.adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, (_path(prev, src, dst) if dst is not None else None)


def bellman_ford(graph, src, dst=None):
    """O(V*E). Handles negative weights; detects negative cycles."""
    dist = {n: INF for n in graph.nodes}
    prev = {src: None}
    dist[src] = 0
    edges = list(graph.edges())
    for _ in range(len(graph.nodes) - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                changed = True
        if not changed:
            break
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            raise ValueError("Negative-weight cycle detected")
    return dist, (_path(prev, src, dst) if dst is not None else None)
