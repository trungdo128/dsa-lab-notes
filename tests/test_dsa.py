import unittest
from dsa.dijkstra import shortest_paths
from dsa.lru_cache import LRUCache


class TestDSA(unittest.TestCase):
    def test_lru_eviction(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("c"), 3)

    def test_dijkstra(self):
        g = {
            "A": [("B", 1), ("C", 4)],
            "B": [("C", 2), ("D", 5)],
            "C": [("D", 1)],
            "D": [],
        }
        dist = shortest_paths(g, "A")
        self.assertEqual(dist["D"], 4.0)


if __name__ == "__main__":
    unittest.main()
