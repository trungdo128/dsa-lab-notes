import heapq


def shortest_paths(graph: dict[str, list[tuple[str, float]]], start: str) -> dict[str, float]:
    dist: dict[str, float] = {start: 0.0}
    heap: list[tuple[float, str]] = [(0.0, start)]
    while heap:
        cur_d, u = heapq.heappop(heap)
        if cur_d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, []):
            nd = cur_d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist
