import unittest
import math
from graph import DeliveryGraph
from shortest_path import ShortestPath

class TestDeliverySystem(unittest.TestCase):
    def setUp(self):
        self.graph = DeliveryGraph()
        self.graph.add_location("L1", "Delhi")
        self.graph.add_location("L2", "Jaipur")
        self.graph.add_location("L3", "Agra")
        self.graph.add_location("L4", "Patna")
        self.graph.add_road("L1", "L2", 5)
        self.graph.add_road("L2", "L3", 3)
        self.graph.add_road("L1", "L3", 15)
        self.shortest_path = ShortestPath(self.graph)

    def test_valid_shortest_path(self):
        path, distance = self.shortest_path.find_shortest_path(
            "Delhi", "Agra"
        )
        self.assertEqual(path, ["Delhi", "Jaipur", "Agra"])
        self.assertEqual(distance, 8)

    def test_bidirectional_route(self):
        path, distance = self.shortest_path.find_shortest_path(
            "Agra", "Delhi"
        )
        self.assertEqual(path, ["Agra", "Jaipur", "Delhi"])
        self.assertEqual(distance, 8)

    def test_invalid_city(self):
        with self.assertRaises(ValueError):
            self.shortest_path.find_shortest_path("Delhi", "Mumbai")

    def test_disconnected_graph(self):
        path, distance = self.shortest_path.find_shortest_path(
            "Delhi", "Patna"
        )
        self.assertIsNone(path)
        self.assertTrue(math.isinf(distance))

    def test_zero_distance_road(self):
        self.graph.add_road("L3", "L4", 0)
        path, distance = self.shortest_path.find_shortest_path(
            "Delhi", "Patna"
        )
        self.assertEqual(distance, 8)
        self.assertEqual(path, ["Delhi", "Jaipur", "Agra", "Patna"])

    def test_duplicate_location(self):
        with self.assertRaises(ValueError):
            self.graph.add_location("L1", "Mumbai")

if __name__ == "__main__":
    unittest.main(verbosity=2)
