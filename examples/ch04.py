"""Ch4 最优值与方案一起求。字符串下标从 0 开始，物品、矩阵编号从 1 开始。"""


def lcs(x, y):
    m, n = len(x), len(y)
    c = [[0] * (n + 1) for _ in range(m + 1)]
    for i, a in enumerate(x, 1):
        for j, b in enumerate(y, 1):
            if a == b:
                c[i][j] = c[i - 1][j - 1] + 1
            else:
                c[i][j] = max(c[i - 1][j], c[i][j - 1])
    i, j = m, n
    ans = []
    while i and j:
        if x[i - 1] == y[j - 1]:
            ans.append(x[i - 1])
            i -= 1
            j -= 1
        elif c[i - 1][j] >= c[i][j - 1]:  # 与图中一致，平局向上
            i -= 1
        else:
            j -= 1
    return c[m][n], "".join(reversed(ans))


def matrix_chain(p):
    """维数为 p[i-1] × p[i] 的矩阵链，返回标量乘法次数和括号。"""
    n = len(p) - 1
    if n < 1 or min(p) <= 0:
        raise ValueError("至少需要一个矩阵，维数必须为正")
    m = [[0] * (n + 1) for _ in range(n + 1)]
    cut = [[0] * (n + 1) for _ in range(n + 1)]
    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            m[i][j], cut[i][j] = min(
                (m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j], k)
                for k in range(i, j)
            )
    result = []

    def emit(i, j):
        if i == j:
            result.append(f"A{i}")
            return
        k = cut[i][j]
        result.append("(")
        emit(i, k)
        emit(k + 1, j)
        result.append(")")

    emit(1, n)
    return m[1][n], "".join(result)


def knapsack(items, capacity):
    """使用后缀表，平局优先跳过。items 是 (重量, 价值) 列表。"""
    n = len(items)
    if capacity < 0 or any(w <= 0 for w, _ in items):
        raise ValueError("容量非负，重量为正")
    m = [[0] * (capacity + 1) for _ in range(n + 2)]
    for i in range(n, 0, -1):
        w, v = items[i - 1]
        for j in range(capacity + 1):
            m[i][j] = m[i + 1][j]
            if j >= w:
                m[i][j] = max(m[i][j], m[i + 1][j - w] + v)
    j = capacity
    chosen = []
    for i in range(1, n + 1):
        if m[i][j] != m[i + 1][j]:
            j -= items[i - 1][0]
            chosen.append(i)
    return m[1][capacity], chosen


def prefix(w):
    pi = [0] * len(w)
    j = 0
    for i in range(1, len(w)):
        while j and w[i] != w[j]:
            j = pi[j - 1]
        if w[i] == w[j]:
            j += 1
        pi[i] = j
    return pi


def find_first(s, w, trace=False):
    if not w:
        return 0
    pi = prefix(w)
    j = 0
    for i, ch in enumerate(s):
        while j and ch != w[j]:
            if trace:
                print(f"i={i}，模式回退 {j} → {pi[j-1]}")
            j = pi[j - 1]
        if ch == w[j]:
            j += 1
        if trace:
            print(f"读完 S[{i}]={ch}，匹配长度 {j}")
        if j == len(w):
            return i - j + 1
    return -1


if __name__ == "__main__":
    print("LCS", lcs("ABCBDAB", "BDCABA"))
    print("矩阵链乘", matrix_chain([10, 100, 5, 50]))
    print("0/1 背包", knapsack([(2, 3), (3, 4), (4, 5), (1, 2)], 5))
    print("前缀表", prefix("ABAC"))
    print("首次出现下标", find_first("ABDABABAC", "ABAC", trace=True))
