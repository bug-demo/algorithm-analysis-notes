"""Ch7 逐步模拟纸带，以及顶点覆盖到集合覆盖的变换。"""


def paired(word, trace=False):
    """判定 0^n 1^n，n≥1。转移为 (新状态, 写入字符, 移动方向)。"""
    if set(word) - {"0", "1"}:
        return False
    rules = {
        (0, "0"): (1, "X", 1), (0, "Y"): (3, "Y", 1),
        (1, "0"): (1, "0", 1), (1, "Y"): (1, "Y", 1), (1, "1"): (2, "Y", -1),
        (2, "0"): (2, "0", -1), (2, "Y"): (2, "Y", -1), (2, "X"): (0, "X", 1),
        (3, "Y"): (3, "Y", 1), (3, "B"): (4, "B", 1),
    }
    tape = list(word) + ["B"]
    head = state = 0
    while state != 4:
        if trace:
            print("".join(tape[:head]) + f"[q{state}]" + "".join(tape[head:]))
        rule = rules.get((state, tape[head]))
        if rule is None:
            return False
        state, tape[head], move = rule
        head += move
    return True


def two_blocks(word):
    """判定 0^n 1^m，n,m≥1。"""
    state = 0
    rules = {(0, "0"): 1, (1, "0"): 1, (1, "1"): 2, (2, "1"): 2}
    for ch in word:
        state = rules.get((state, ch))
        if state is None:
            return False
    return state == 2


def vc_to_sc(vertices, edges, k):
    """以边的编号为全集元素，保存每个顶点关联的边编号。"""
    sets = {v: set() for v in vertices}
    universe = set()
    for i, (u, v) in enumerate(edges):
        universe.add(i)
        sets[u].add(i)
        sets[v].add(i)
    return universe, sets, k


if __name__ == "__main__":
    print("0011 的配对过程", paired("0011", trace=True))
    print("00111 的两种判定", paired("00111"), two_blocks("00111"))
    print("边编号全集、集族、预算", vc_to_sc("abcd", ["ab", "bc", "cd"], 2))
