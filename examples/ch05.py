"""Ch5 活动选择、哈夫曼树、Kruskal 与单位时间调度。"""

from heapq import heapify, heappop, heappush
from itertools import count


def activities(requests):
    """每个申请为 (名称, 开始时间, 结束时间)，允许首尾衔接。"""
    end = float("-inf")
    chosen = []
    for name, start, finish in sorted(requests, key=lambda row: row[2]):
        if start >= end:
            chosen.append(name)
            end = finish
    return chosen


def huffman(freq):
    """按权重合并。相同权重用递增编号打破平局。"""
    order = count()
    heap = [(w, next(order), symbol) for symbol, w in freq.items()]
    heapify(heap)
    if not heap:
        return {}, 0
    while len(heap) > 1:
        x, _, left = heappop(heap)
        y, _, right = heappop(heap)
        heappush(heap, (x + y, next(order), (left, right)))
    codes = {}
    stack = [(heap[0][2], "")]
    while stack:
        node, path = stack.pop()
        if isinstance(node, tuple):
            stack.append((node[1], path + "1"))
            stack.append((node[0], path + "0"))
        else:
            codes[node] = path or "0"  # 单一字符时也约定至少一位
    return codes, sum(freq[s] * len(bits) for s, bits in codes.items())


def kruskal(vertices, edges):
    """edges 每项为 (权重, 端点, 端点)，图不连通时返回森林。"""
    parent = {v: v for v in vertices}
    size = {v: 1 for v in parent}

    def find(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree = []
    for w, u, v in sorted(edges, key=lambda e: e[0]):
        a, b = find(u), find(v)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        tree.append((w, u, v))
    return sum(e[0] for e in tree), tree


def schedule(tasks):
    """tasks 为 (名称, 正整数期限, 逾期罚款) 列表。"""
    slots = [None] * len(tasks)
    late = []
    penalty = 0
    for task, deadline, fine in sorted(tasks, key=lambda r: -r[2]):
        for i in range(min(deadline, len(slots)) - 1, -1, -1):
            if slots[i] is None:
                slots[i] = task
                break
        else:
            penalty += fine
            late.append(task)
    return [s for s in slots if s is not None] + late, penalty


EDGES = [(50, "x", "y"), (60, "z", "u"), (70, "v", "u"), (75, "v", "z"),
         (80, "x", "z"), (90, "y", "z"), (200, "y", "v"), (300, "x", "u")]

if __name__ == "__main__":
    print("选中的活动", activities([
        ("研究组组会", 830, 1030), ("项目讨论", 830, 930), ("学生活动", 1000, 1130),
        ("实验讨论", 930, 1030), ("面试", 1100, 1300)]))
    print("码字与总位数", huffman(dict(a=45, b=13, c=12, d=16, e=9, f=5)))
    print("总重与树边", kruskal("xyzuv", EDGES))
    print("任务顺序与罚款", schedule([("A", 2, 60), ("B", 1, 50), ("C", 2, 40), ("D", 3, 30)]))
