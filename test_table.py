import random
import unittest

from double_hash_table import DoubleHashTable, fnv1a, djb2


class TableTests(unittest.TestCase):
    def test_put_get_replace_size(self):
        t = DoubleHashTable(fnv1a, djb2)
        self.assertTrue(t.put("a", 1))
        self.assertFalse(t.put("a", 2))
        self.assertEqual(t.get("a"), 2)
        self.assertEqual(len(t), 1)
        self.assertIsNone(t.get("missing"))
        self.assertNotIn("missing", t)

    def test_growth_keeps_keys_and_load(self):
        t = DoubleHashTable(fnv1a, djb2)
        for i in range(1000):
            t.put(f"k{i}", i)
            self.assertLessEqual(len(t), t.capacity * DoubleHashTable.MAX_LOAD)
        self.assertEqual(len(t), 1000)
        self.assertTrue(all(t.get(f"k{i}") == i for i in range(1000)))
        self.assertIsNone(t.get("k1000"))

    def test_all_collisions(self):
        t = DoubleHashTable(lambda s: 7, lambda s: 3)
        for i in range(50):
            t.put(f"k{i}", i)
        self.assertTrue(all(t.get(f"k{i}") == i for i in range(50)))
        self.assertIsNone(t.get("absent"))

    def test_matches_dict_random(self):
        rnd = random.Random(1)
        t, d = DoubleHashTable(fnv1a, djb2), {}
        for _ in range(5000):
            k = str(rnd.randint(0, 800))
            v = rnd.random()
            t.put(k, v)
            d[k] = v
        self.assertEqual(len(t), len(d))
        for k, v in d.items():
            self.assertEqual(t.get(k), v)

    def test_bad_capacity(self):
        with self.assertRaises(ValueError):
            DoubleHashTable(fnv1a, djb2, capacity=6)


if __name__ == "__main__":
    unittest.main()
