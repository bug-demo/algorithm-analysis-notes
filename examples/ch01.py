"""Ch1 逐轮记录插入排序的有序前缀和右移次数。"""


def insertion_sort(a, trace=False):
    """原地稳定排序，返回右移总数。"""
    total = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
        moves = i - j - 1
        total += moves
        if trace:
            print(f"插入 {key}，右移 {moves} 项，有序前缀 {a[:i+1]}")
    return total


if __name__ == "__main__":
    values = [5, 2, 4, 6, 1, 3]
    count = insertion_sort(values, trace=True)
    print("总计", count)
    assert count == 9 and values == [1, 2, 3, 4, 5, 6]
