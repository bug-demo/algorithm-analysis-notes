"""Ch3 归并计数、乘法分解和二维最近点对。"""

from itertools import combinations
from math import hypot


def inversions(a):
    """返回有序副本和严格逆序数。"""
    if len(a) <= 1:
        return list(a), 0
    mid = len(a) // 2
    left, p = inversions(a[:mid])
    right, q = inversions(a[mid:])
    out = []
    i = j = cross = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
            cross += len(left) - i
    return out + left[i:] + right[j:], p + q + cross


def karatsuba(x, y):
    """对任意两整数使用差式分解，负号单独处理。"""
    if x < 0 or y < 0:
        sign = -1 if (x < 0) != (y < 0) else 1
        return sign * karatsuba(abs(x), abs(y))
    if x < 2 or y < 2:
        return x * y
    half = (max(x.bit_length(), y.bit_length()) + 1) // 2
    base = 1 << half
    a, b = divmod(x, base)
    c, d = divmod(y, base)
    p, q = karatsuba(a, c), karatsuba(b, d)
    r = karatsuba(a - b, d - c)
    return p * base**2 + (p + q + r) * base + q


def strassen2(a, b):
    """用 2×2 的标量块验算讲义中七个中间量的下标。"""
    (a11, a12), (a21, a22) = a
    (b11, b12), (b21, b22) = b
    m1 = a11 * (b12 - b22)
    m2 = (a11 + a12) * b22
    m3 = (a21 + a22) * b11
    m4 = a22 * (b21 - b11)
    m5 = (a11 + a22) * (b11 + b22)
    m6 = (a12 - a22) * (b21 + b22)
    m7 = (a11 - a21) * (b11 + b12)
    return [[m5 + m4 - m2 + m6, m1 + m2],
            [m3 + m4, m5 + m1 - m3 - m7]]


def closest(points):
    """返回最小距离和对应的两个输入下标。编号能区分坐标相同的点。"""
    if len(points) < 2:
        raise ValueError("需要至少两个点")
    ids = range(len(points))
    xorder = sorted(ids, key=lambda i: (points[i][0], points[i][1], i))
    yorder = sorted(ids, key=lambda i: (points[i][1], points[i][0], i))

    def pair(i, j):
        a, b = points[i], points[j]
        return hypot(a[0] - b[0], a[1] - b[1]), i, j

    def solve(xs, ys):
        if len(xs) <= 3:
            return min(pair(i, j) for i, j in combinations(xs, 2))
        mid = len(xs) // 2
        line = (points[xs[mid - 1]][0] + points[xs[mid]][0]) / 2
        in_left = set(xs[:mid])
        yl = [i for i in ys if i in in_left]
        yr = [i for i in ys if i not in in_left]
        best = min(solve(xs[:mid], yl), solve(xs[mid:], yr))
        d = best[0]
        if d == 0:
            return best
        right = [i for i in yr if points[i][0] <= line + d]
        lo = hi = 0
        for i in yl:
            x, y = points[i]
            if x < line - d:
                continue
            while lo < len(right) and points[right[lo]][1] < y - d:
                lo += 1
            hi = max(lo, hi)
            while hi < len(right) and points[right[hi]][1] <= y + d:
                hi += 1
            for pos in range(lo, hi):
                best = min(best, pair(i, right[pos]))
        return best

    return solve(xorder, yorder)


if __name__ == "__main__":
    print("排序与逆序数", inversions([2, 4, 1, 3, 5]))
    print("整数乘法", karatsuba(23, 47))
    print("矩阵乘法", strassen2([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
    print("最近距离及点下标", closest([(0, 0), (1, 100), (2, 0), (9, 8)]))
