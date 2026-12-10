"""Dijkstra ve Bellman-Ford doğruluk testleri: python test.py"""

import math
import unittest

from graph import (add_node, create_book_example, create_sample_network,
                   generate_random_graph)
from dijkstra import dijkstra
from bellman_ford import bellman_ford

ALGORITHMS = (dijkstra, bellman_ford)


def yol_maliyeti(graph, path):
    return sum(graph[u][v] for u, v in zip(path, path[1:]))


class ShortestPathTests(unittest.TestCase):
    def check_result(self, graph, source, target, result, expected):
        path, cost = result
        self.assertEqual(cost, expected)
        if math.isinf(expected):
            self.assertEqual(path, [])
            return
        self.assertTrue(path)
        self.assertEqual(path[0], source)
        self.assertEqual(path[-1], target)
        self.assertEqual(len(path), len(set(path)))
        for u, v in zip(path, path[1:]):
            self.assertIn(v, graph[u])
        self.assertEqual(yol_maliyeti(graph, path), cost)
        if source == target:
            self.assertEqual(path, [source])

    def compare(self, graph, source, target, expected=None):
        result_d = dijkstra(graph, source, target)
        result_b = bellman_ford(graph, source, target)
        self.assertEqual(result_d[1], result_b[1])
        if expected is None:
            expected = result_d[1]
        self.check_result(graph, source, target, result_d, expected)
        self.check_result(graph, source, target, result_b, expected)

    def test_manual_graph(self):
        # A -> B -> C -> D = 2 + 1 + 3 = 6
        graph = {"A": {"B": 2, "C": 5}, "B": {"A": 2, "C": 1, "D": 7},
                 "C": {"A": 5, "B": 1, "D": 3}, "D": {"B": 7, "C": 3}}
        for target, expected in {"A": 0, "B": 2, "C": 3, "D": 6}.items():
            with self.subTest(target=target):
                self.compare(graph, "A", target, expected)

    def test_book_expected_costs(self):
        graph = create_book_example()
        for target, expected in {"A": 0, "B": 1, "C": 4, "D": 3,
                                 "E": 4, "F": 6, "G": 10}.items():
            with self.subTest(target=target):
                self.compare(graph, "A", target, expected)

    def test_sample_expected_costs(self):
        graph = create_sample_network()
        expected = [0, 3, 2, 8, 10, 12, 14, 16, 15, 17]
        for i, cost in enumerate(expected, 1):
            with self.subTest(target=f"R{i}"):
                self.compare(graph, "R1", f"R{i}", cost)

    def test_all_pairs(self):
        for graph in (create_book_example(), create_sample_network()):
            for source in graph:
                for target in graph:
                    with self.subTest(source=source, target=target):
                        self.compare(graph, source, target)

    def test_random_graphs(self):
        for n in (10, 50):
            for seed in (1, 2, 3):
                graph = generate_random_graph(n, seed=seed)
                for source, target in (("R1", f"R{n}"), (f"R{n}", "R1"),
                                       ("R2", f"R{n // 2}")):
                    with self.subTest(n=n, seed=seed, source=source, target=target):
                        self.compare(graph, source, target)

    def test_source_equals_target(self):
        self.compare(create_sample_network(), "R1", "R1", 0)
        self.compare({"A": {}}, "A", "A", 0)

    def test_unreachable(self):
        graph = create_sample_network()
        add_node(graph, "X")
        self.compare(graph, "R1", "X", float("inf"))
        self.compare(graph, "X", "R1", float("inf"))
        self.compare(graph, "X", "X", 0)

    def test_unknown_nodes(self):
        graph = create_sample_network()
        for source, target in (("X", "R1"), ("R1", "X"), ("X", "X")):
            messages = []
            for algorithm in ALGORITHMS:
                with self.subTest(algorithm=algorithm.__name__, source=source, target=target):
                    with self.assertRaises(ValueError) as error:
                        algorithm(graph, source, target)
                    messages.append(str(error.exception))
            self.assertEqual(messages[0], messages[1])

    def test_equal_cost_paths(self):
        graph = {"A": {"B": 1, "C": 1}, "B": {"A": 1, "D": 2},
                 "C": {"A": 1, "D": 2}, "D": {"B": 2, "C": 2}}
        self.compare(graph, "A", "D", 3)

    def test_zero_weight(self):
        graph = {"A": {"B": 0, "C": 5}, "B": {"A": 0, "C": 2},
                 "C": {"A": 5, "B": 2}}
        self.compare(graph, "A", "C", 2)
        self.compare(graph, "A", "B", 0)

    def test_negative_edge_without_cycle(self):
        # Yönlü graf: gecikme ağı dışında, yalnızca Bellman-Ford testi.
        graph = {"A": {"B": 4, "C": 5}, "B": {"C": -2}, "C": {"D": 3}, "D": {}}
        self.check_result(graph, "A", "D", bellman_ford(graph, "A", "D"), 5)

    def test_reachable_negative_cycle(self):
        graph = {"A": {"B": 1}, "B": {"C": -3}, "C": {"A": 1}}
        for target in ("C", "A"):
            with self.subTest(target=target):
                with self.assertRaises(ValueError):
                    bellman_ford(graph, "A", target)

    def test_unreachable_negative_cycle(self):
        graph = {"A": {"B": 2}, "B": {}, "X": {"Y": -2}, "Y": {"X": 1}}
        self.check_result(graph, "A", "B", bellman_ford(graph, "A", "B"), 2)
        self.check_result(graph, "A", "X", bellman_ford(graph, "A", "X"), float("inf"))

    def test_graph_not_modified(self):
        graph = create_sample_network()
        before = {u: neighbors.copy() for u, neighbors in graph.items()}
        self.compare(graph, "R1", "R10", 17)
        self.assertEqual(graph, before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
