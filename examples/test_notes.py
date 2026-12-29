"""从仓库根目录运行 python -B -m unittest discover -s examples -v。"""

from itertools import combinations, product
from math import dist
from random import Random
import unittest

import ch01
import ch02
import ch03
import ch04
import ch05
import ch06
import ch07
import ch08


def subsets(values):
    return (part for k in range(len(values) + 1) for part in combinations(values, k))


class NotesTests(unittest.TestCase):
    def test_sort_and_inversions(self):
        for n in range(7):
            for a in product(range(3), repeat=n):
                expected = sum(x > y for x, y in combinations(a, 2))
                copy = list(a)
                self.assertEqual(ch01.insertion_sort(copy), expected)
                self.assertEqual(copy, sorted(a))
                self.assertEqual(ch03.inversions(a), (copy, expected))

    def test_recurrence(self):
        for h in range(12):
            size = 2**h
            self.assertEqual(sum(t for _, _, t in ch02.levels(size)), (h + 1) * size)
        with self.assertRaises(ValueError):
            list(ch02.levels(7))

    def test_multiplications(self):
        rng = Random(2026)
        for _ in range(150):
            a, b = (rng.randrange(-1000000, 1000000) for _ in range(2))
            self.assertEqual(ch03.karatsuba(a, b), a * b)
            x, y = ([[rng.randrange(-9, 10) for _ in range(2)] for _ in range(2)]
                    for _ in range(2))
            gold = [[sum(x[i][k] * y[k][j] for k in range(2))
                     for j in range(2)] for i in range(2)]
            self.assertEqual(ch03.strassen2(x, y), gold)

    def test_closest(self):
        rng = Random(9)
        for n in range(2, 34):
            for width in [1, 6, 100]:
                pts = [(rng.randrange(width), rng.randrange(50)) for _ in range(n)]
                d, i, j = ch03.closest(pts)
                self.assertNotEqual(i, j)
                self.assertAlmostEqual(d, dist(pts[i], pts[j]))
                self.assertAlmostEqual(d, min(dist(a, b) for a, b in combinations(pts, 2)))

    def test_lcs_matrix_chain(self):
        self.assertEqual(ch04.lcs("ABCBDAB", "BDCABA"), (4, "BCBA"))
        self.assertEqual(ch04.lcs("", "xyz"), (0, ""))
        self.assertEqual(ch04.matrix_chain([10, 100, 5, 50]), (7500, "((A1A2)A3)"))
        self.assertEqual(ch04.matrix_chain([7, 9]), (0, "A1"))
        self.assertEqual(ch04.matrix_chain([30, 35, 15, 5, 10, 20, 25])[0], 15125)

    def test_knapsack(self):
        rng = Random(17)
        for n in range(8):
            items = [(rng.randint(1, 9), rng.randint(1, 10)) for _ in range(n)]
            for cap in range(12):
                value, chosen = ch04.knapsack(items, cap)
                gold = max(sum(v for w, v in ss) for ss in subsets(items)
                           if sum(w for w, v in ss) <= cap)
                self.assertEqual(value, gold)
                self.assertEqual(value, sum(items[i - 1][1] for i in chosen))
                self.assertLessEqual(sum(items[i - 1][0] for i in chosen), cap)
                self.assertEqual(len(chosen), len(set(chosen)))
        self.assertEqual(ch04.knapsack([(2, 3), (3, 4), (4, 5), (1, 2)], 5), (7, [3, 4]))

    def test_kmp(self):
        words = ["".join(s) for n in range(7) for s in product("ab", repeat=n)]
        for s in words:
            for w in words:
                self.assertEqual(ch04.find_first(s, w), s.find(w))
        self.assertEqual(ch04.find_first("ABDABABAC", "ABAC"), 5)
        self.assertEqual(ch04.prefix("ABCDABD"), [0, 0, 0, 0, 1, 2, 0])

    def test_greedy(self):
        self.assertEqual(ch05.activities([("a", 0, 4), ("b", 0, 2), ("c", 2, 4)]), ["b", "c"])
        codes, total = ch05.huffman(dict(a=45, b=13, c=12, d=16, e=9, f=5))
        self.assertEqual(total, 224)
        self.assertEqual(codes["f"], "1100")
        self.assertTrue(all(not b.startswith(a) for a in codes.values()
                            for b in codes.values() if a != b))
        self.assertEqual(ch05.kruskal("xyzuv", ch05.EDGES)[0], 260)
        tasks = [("A", 2, 60), ("B", 1, 50), ("C", 2, 40), ("D", 3, 30)]
        self.assertEqual(ch05.schedule(tasks), (list("BADC"), 40))

    def test_shortest(self):
        d, neg = ch06.floyd("sabt", ch06.ROADS)
        self.assertFalse(neg)
        for start in "sabt":
            self.assertEqual(d[start], ch06.dijkstra("sabt", ch06.ROADS, start)[0])
        self.assertEqual(d["s"]["t"], 4)
        with self.assertRaises(ValueError):
            ch06.dijkstra("ab", [("a", "b", -1)], "a")
        self.assertTrue(ch06.floyd("ab", [("a", "b", -1), ("b", "a", 0)])[1])

    def test_flow_cut(self):
        residual = ch06.network(ch06.CITIES)
        self.assertEqual(ch06.augment(residual, [1, 2, 3, 5]), 4)
        self.assertEqual(ch06.augment(residual, [1, 3, 2, 4, 5]), 3)
        self.assertEqual(4 - residual[2][3], 1)
        self.assertEqual(ch06.max_flow(ch06.CITIES, 1, 5)[:2], (7, {1, 2, 3}))
        rng = Random(6)
        for n in range(2, 8):
            for _ in range(20):
                edges = [(u, v, rng.randint(1, 9)) for u in range(n) for v in range(n)
                         if u != v and rng.random() < 0.33]

                def capacity(s):
                    return sum(w for u, v, w in edges if u in s and v not in s)

                flow, side, _ = ch06.max_flow(edges, 0, n - 1)
                self.assertEqual(flow, capacity(side))
                self.assertEqual(flow, min(capacity({0, *a}) for a in subsets(range(1, n-1))))

    def test_machines(self):
        for n in range(10):
            for row in product("01", repeat=n):
                s = "".join(row)
                a, b = s.count("0"), s.count("1")
                blocks = a > 0 and b > 0 and s == "0"*a + "1"*b
                self.assertEqual(ch07.two_blocks(s), blocks)
                self.assertEqual(ch07.paired(s), blocks and a == b)

    def test_reduction_and_ratio(self):
        vertices = "abcd"
        for edges in subsets(list(combinations(vertices, 2))):
            universe, family, _ = ch07.vc_to_sc(vertices, edges, 2)
            sizes = []
            for chosen in subsets(vertices):
                covered = all(a in chosen or b in chosen for a, b in edges)
                union = set().union(*(family[v] for v in chosen))
                self.assertEqual(covered, union == universe)
                if covered:
                    sizes.append(len(chosen))
            matching, ans = ch08.cover(edges)
            self.assertTrue(all(u in ans or v in ans for u, v in edges))
            self.assertEqual(len(ans), 2 * len(matching))
            self.assertLessEqual(len(ans), 2 * min(sizes))

    def test_chapter8_examples(self):
        self.assertEqual(len(ch08.cover(ch08.GRAPH)[1]), 6)
        self.assertTrue(all(set(edge) & set("bed") for edge in ch08.GRAPH))
        result = ch08.set_cover(range(1, 13), ch08.FAMILY)
        self.assertEqual([(k, len(s)) for k, s in result], [(1, 6), (4, 3), (5, 2), (3, 1)])
        self.assertEqual(set.union(*(ch08.FAMILY[i] for i in (3, 4, 5))), set(range(1, 13)))
        self.assertEqual(ch08.pi_estimate(100), (80, 3.2))
        self.assertEqual(ch08.pi_estimate(1600), (1257, 3.1425))
        self.assertEqual(sum(a or not b or c for a, b, c in product([False, True], repeat=3)), 7)
        with self.assertRaises(ValueError):
            ch08.random_assignment([(1, 1, 2)])


if __name__ == "__main__":
    unittest.main()
