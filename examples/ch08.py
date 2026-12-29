"""Ch8 匹配、贪心集合覆盖与可复现的随机抽样。"""

from random import Random


def cover(edges):
    """返回一个匹配和它的全部端点。边用两个顶点表示。"""
    selected = set()
    matching = []
    for u, v in edges:
        if u not in selected and v not in selected:
            matching.append((u, v))
            selected.update((u, v))
    return matching, selected


def set_cover(universe, family):
    """返回 (集合编号, 新增覆盖) 列表。并列时按字典插入顺序选。"""
    left = set(universe)
    result = []
    while left:
        if not family:
            raise ValueError("无法覆盖全集")
        name = max(family, key=lambda k: len(family[k] & left))
        new = family[name] & left
        if not new:
            raise ValueError("无法覆盖全集")
        result.append((name, new))
        left -= new
    return result


def pi_estimate(n, seed=42):
    if n <= 0:
        raise ValueError("样本数必须为正")
    rng = Random(seed)
    hits = 0
    for _ in range(n):
        x, y = rng.uniform(-1, 1), rng.uniform(-1, 1)
        hits += x * x + y * y <= 1
    return hits, 4 * hits / n


def random_assignment(clauses, seed=42):
    """用正整数表示变量编号，负整数表示否定。每个变量只抽样一次。"""
    rng = Random(seed)
    values = {}
    for clause in clauses:
        if len(clause) != 3 or 0 in clause or len(set(map(abs, clause))) != 3:
            raise ValueError("每个子句需要三个不同的非零变量编号")
        for lit in clause:
            if abs(lit) not in values:
                values[abs(lit)] = bool(rng.randrange(2))
    score = sum(any(values[abs(lit)] == (lit > 0) for lit in row) for row in clauses)
    return values, score


GRAPH = ["bc", "ef", "dg", "ab", "cd", "ce", "de", "df"]
FAMILY = {1: {1, 2, 3, 4, 5, 6}, 2: {5, 6, 8, 9}, 3: {1, 4, 7, 10},
          4: {2, 5, 7, 8, 11}, 5: {3, 6, 9, 12}, 6: {10, 11}}

if __name__ == "__main__":
    match, result = cover(GRAPH)
    print("匹配与点集", match, sorted(result))
    print("集合覆盖", set_cover(range(1, 13), FAMILY))
    for n in (100, 1600):
        print("样本量、命中数与估计值", n, pi_estimate(n))
    formula = [(1, 2, 3), (-1, 2, 4), (-2, 3, 5), (-3, -4, -5)]
    print("一次随机赋值与满足子句数", random_assignment(formula))
