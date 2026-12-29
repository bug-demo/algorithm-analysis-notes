"""Ch6 单源最短路、全源最短路与最大流。图均用有向边列表表示。"""

from collections import defaultdict, deque
from heapq import heappop, heappush
from math import inf


def dijkstra(vertices, edges, source):
    """边为 (起点, 终点, 非负权)。堆里旧的距离条目会被跳过。"""
    adj = defaultdict(list)
    for u, v, w in edges:
        if w < 0:
            raise ValueError("Dijkstra 要求非负权")
        adj[u].append((v, w))
    dist = dict.fromkeys(vertices, inf)
    dist[source] = 0
    prev = {}
    heap = [(0, source)]
    while heap:
        du, u = heappop(heap)
        if du != dist[u]:
            continue
        for v, w in adj[u]:
            if du + w < dist[v]:
                dist[v] = du + w
                prev[v] = u
                heappush(heap, (dist[v], v))
    return dist, prev


def floyd(vertices, edges):
    """返回点对距离及处在负权闭合游走上的顶点，有负环时须另判受影响点对。"""
    vertices = list(vertices)
    d = {u: {v: 0 if u == v else inf for v in vertices} for u in vertices}
    for u, v, w in edges:
        d[u][v] = min(d[u][v], w)
    for k in vertices:
        for i in vertices:
            for j in vertices:
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d, {v for v in vertices if d[v][v] < 0}


def network(edges):
    r = defaultdict(dict)
    for u, v, c in edges:
        if c < 0:
            raise ValueError("容量不得为负")
        r[u][v] = r[u].get(v, 0) + c
        r[v].setdefault(u, 0)
    return r


def augment(r, path):
    """沿给定简单路径增广，原地更新正向和反向残量。"""
    arcs = list(zip(path, path[1:]))
    if not arcs or len(path) != len(set(path)):
        raise ValueError("路径至少有一条边且不可重复顶点")
    delta = min(r[u].get(v, 0) for u, v in arcs)
    if delta <= 0:
        raise ValueError("路径上有非正残量")
    for u, v in arcs:
        r[u][v] -= delta
        r[v][u] += delta
    return delta


def max_flow(edges, source, sink):
    """Edmonds–Karp 返回流值、一个最小割的源侧，以及各轮增广路径。"""
    if source == sink:
        raise ValueError("源汇不能相同")
    r = network(edges)
    value = 0
    steps = []
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            u = queue.popleft()
            for v, capacity in r[u].items():
                if capacity > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            return value, set(parent), steps
        path = [sink]
        while path[-1] != source:
            path.append(parent[path[-1]])
        path.reverse()
        delta = augment(r, path)
        steps.append((path, delta))
        value += delta


ROADS = [("s", "a", 4), ("s", "b", 1), ("b", "a", 2), ("a", "t", 1), ("b", "t", 6)]
CITIES = [(1, 2, 4), (1, 3, 6), (2, 3, 4), (2, 4, 3), (3, 5, 4), (4, 5, 5)]

if __name__ == "__main__":
    print("Dijkstra 距离和前驱", dijkstra("sabt", ROADS, "s"))
    print("Floyd 从 s 出发的一行", floyd("sabt", ROADS)[0]["s"])
    residual = network(CITIES)
    for path in [[1, 2, 3, 5], [1, 3, 2, 4, 5]]:
        print("指定路径", path, "增加", augment(residual, path))
    print("边 2→3 的最终流量", 4 - residual[2][3])
    print("BFS 求得的最大流、割源侧和路径", max_flow(CITIES, 1, 5))
