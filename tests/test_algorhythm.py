import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from algorhythm import *
from algorhythm.visual import COMPLEXITY


class SortingTests(unittest.TestCase):
    SORTS = [bubble_sort, selection_sort, insertion_sort, merge_sort, quicksort, heap_sort]
    STEPS = [bubble_sort_steps, selection_sort_steps, insertion_sort_steps,
             merge_sort_steps, quicksort_steps, heap_sort_steps]

    def test_all_sorts(self):
        data = [5, 2, 9, 1, 5, 6, -3]
        expected = sorted(data)
        for fn in self.SORTS:
            with self.subTest(fn=fn.__name__):
                self.assertEqual(fn(data), expected)

    def test_edge_cases(self):
        for fn in self.SORTS:
            self.assertEqual(fn([]), [])
            self.assertEqual(fn([1]), [1])
            self.assertEqual(fn([3, 2, 1]), [1, 2, 3])

    def test_no_mutation(self):
        data = [3, 1, 2]
        bubble_sort(data)
        self.assertEqual(data, [3, 1, 2])

    def test_step_final_matches(self):
        data = [4, 2, 7, 1]
        for steps in self.STEPS:
            with self.subTest(steps=steps.__name__):
                frames = list(steps(data))
                self.assertGreater(len(frames), 0)
                self.assertEqual(frames[-1].array, sorted(data))


class SearchTests(unittest.TestCase):
    def test_binary_search(self):
        data = [1, 3, 5, 7, 9]
        self.assertEqual(binary_search(data, 7), 3)
        self.assertEqual(binary_search(data, 1), 0)
        self.assertEqual(binary_search(data, 10), -1)
        self.assertEqual(binary_search([], 5), -1)

    def test_linear_search(self):
        self.assertEqual(linear_search([4, 2, 8], 2), 1)
        self.assertEqual(linear_search([4, 2, 8], 99), -1)

    def test_steps_return(self):
        g = binary_search_steps([1, 3, 5], 3)
        steps = list(g)
        # generator's return value accessible via StopIteration
        g2 = binary_search_steps([1, 3, 5], 3)
        try:
            while True:
                next(g2)
        except StopIteration as e:
            self.assertEqual(e.value, 1)
        self.assertGreater(len(steps), 0)


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        self.wg = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)],
                   "C": [("D", 1)], "D": []}

    def test_bfs(self):
        order = bfs(self.g, "A")
        self.assertEqual(order[0], "A")
        self.assertEqual(set(order), {"A", "B", "C", "D"})

    def test_dfs(self):
        order = dfs(self.g, "A")
        self.assertEqual(set(order), {"A", "B", "C", "D"})

    def test_dijkstra(self):
        d = dijkstra(self.wg, "A")
        self.assertEqual(d["A"], 0)
        self.assertEqual(d["B"], 1)
        self.assertEqual(d["C"], 3)
        self.assertEqual(d["D"], 4)

    def test_topological(self):
        dag = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        order = topological_sort(dag)
        self.assertEqual(order.index("A") < order.index("B"), True)
        self.assertEqual(order.index("B") < order.index("D"), True)
        self.assertIsNone(topological_sort({"A": ["B"], "B": ["A"]}))

    def test_graph_steps(self):
        for steps in (bfs_steps, dfs_steps):
            with self.subTest(steps=steps.__name__):
                self.assertGreater(len(list(steps(self.g, "A"))), 0)
        self.assertGreater(len(list(dijkstra_steps(self.wg, "A"))), 0)


class DPTests(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)
        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_edit_distance(self):
        self.assertEqual(edit_distance("kitten", "sitting"), 3)
        self.assertEqual(edit_distance("", "abc"), 3)
        self.assertEqual(edit_distance("same", "same"), 0)

    def test_knapsack(self):
        w, v = [2, 3, 4, 5], [3, 4, 5, 6]
        self.assertEqual(knapsack(w, v, 5), 7)
        self.assertEqual(knapsack(w, v, 10), 13)  # items 2+3+5 = value 13

    def test_lcs(self):
        self.assertEqual(lcs("ABCBDAB", "BDCABA"), 4)
        self.assertEqual(lcs("", "abc"), 0)
        self.assertEqual(lcs("abc", "abc"), 3)

    def test_dp_steps(self):
        self.assertGreater(len(list(fibonacci_steps(8))), 0)
        self.assertGreater(len(list(edit_distance_steps("ab", "ac"))), 0)
        self.assertGreater(len(list(knapsack_steps([2, 3], [3, 4], 5))), 0)
        self.assertGreater(len(list(lcs_steps("ab", "ba"))), 0)


class VisualTests(unittest.TestCase):
    def test_bars(self):
        out = Visualiser.bars([1, 3, 2], highlight={"active": [1]})
        self.assertIn("@", out)
        self.assertIn("3", out)

    def test_table(self):
        out = Visualiser.table([[1, 2], [3, 444]])
        self.assertIn("444", out)

    def test_render_snapshot(self):
        from algorhythm.visual import Snapshot
        s = Snapshot("test", array=[3, 1, 2])
        self.assertIn("test", Visualiser().render(s))

    def test_frames_limit(self):
        steps = bubble_sort_steps([5, 4, 3, 2, 1])
        self.assertEqual(len(list(Visualiser(max_frames=3).frames(steps))), 3)

    def test_complexity(self):
        self.assertEqual(complexity("bubble_sort")[0], "O(n^2)")
        self.assertEqual(complexity("binary_search")[0], "O(log n)")
        with self.assertRaises(KeyError):
            complexity("nope")
        self.assertTrue(all(len(v) == 3 for v in COMPLEXITY.values()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
