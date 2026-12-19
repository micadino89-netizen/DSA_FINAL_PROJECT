import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

for folder in (HERE, os.path.dirname(HERE)):
    if folder not in sys.path:
        sys.path.insert(0, folder)

import unittest
from algorithms import bfs_shortest_path as bfs, dfs_path as dfs
from graph_data import GRAPH
from main import find_location

ISOLATED = "Isolated Test Node"


class RouteTests(unittest.TestCase):

    def setUp(self):
        self.graph = {
            name: list(neighbors)
            for name, neighbors in GRAPH.items()
        }
        self.graph[ISOLATED] = []

    def assert_valid(self, route, start, goal):
        self.assertEqual((route[0], route[-1]), (start, goal))

        for a, b in zip(route, route[1:]):
            self.assertIn(b, self.graph[a])

    def test_all_places_are_connected(self):
        for name in GRAPH:
            self.assertTrue(GRAPH[name], name)

    def test_all_pairs_have_valid_routes(self):
        for start in GRAPH:
            for goal in GRAPH:
                short = bfs(self.graph, start, goal)
                deep = dfs(self.graph, start, goal)

                self.assertIsNotNone(short)
                self.assertIsNotNone(deep)

                self.assert_valid(short, start, goal)
                self.assert_valid(deep, start, goal)

                self.assertLessEqual(len(short), len(deep))

    def test_no_route_to_isolated_node(self):
        for search in (bfs, dfs):
            self.assertIsNone(
                search(self.graph, "Rosario Municipal Unit", ISOLATED)
            )

    def test_unknown_location(self):
        self.assertIsNone(find_location(self.graph, "Manila"))


if __name__ == "__main__":
    unittest.main()
