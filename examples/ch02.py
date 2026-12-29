"""Ch2 用逐层求和验证 T(n)=2T(n/2)+n，T(1)=1。"""

from math import log2


def levels(n):
    """依次给出子问题个数、每个的规模、整层代价，含叶子层。"""
    if n < 1 or n & (n - 1):
        raise ValueError("此演示要求 n 是 2 的非负整数次幂")
    number = 1
    while n:
        yield number, n, number * n
        number *= 2
        n //= 2


if __name__ == "__main__":
    for n in (1, 2, 4, 8, 16, 32, 64):
        costs = list(levels(n))
        value = sum(row[2] for row in costs)
        print(f"n={n:2}  各层代价（含基例）{[r[2] for r in costs]}  总计 {value}")
        assert value == n * (log2(n) + 1)
    print("n     n log₂ n     n²    2ⁿ")
    for n in (16, 32, 64):
        print(f"{n:2}    {n*log2(n):7.0f}   {n*n:5}    {2**n}")
