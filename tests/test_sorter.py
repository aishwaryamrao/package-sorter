import unittest
from src.sorter import sort, STANDARD, SPECIAL, REJECTED

class TestSort(unittest.TestCase):
    def test_standard_by_volume_and_mass(self):
        self.assertEqual(sort(10, 10, 10, 1), STANDARD)

    def test_bulky_by_volume(self):
        self.assertEqual(sort(100, 100, 100, 1), SPECIAL)  # 1,000,000 cm^3

    def test_bulky_by_dimension(self):
        self.assertEqual(sort(150, 1, 1, 1), SPECIAL)
        self.assertEqual(sort(1, 150, 1, 1), SPECIAL)
        self.assertEqual(sort(1, 1, 150, 1), SPECIAL)

    def test_heavy_only(self):
        self.assertEqual(sort(10, 10, 10, 20), SPECIAL)

    def test_rejected_both(self):
        self.assertEqual(sort(150, 150, 1, 20), REJECTED)
        self.assertEqual(sort(100, 100, 100, 20), REJECTED)

    def test_boundaries(self):
        self.assertEqual(sort(99.9999, 99.9999, 99.9999, 19.9999), STANDARD)
        self.assertEqual(sort(150, 149, 149, 0), SPECIAL)
        self.assertEqual(sort(100, 100, 100, 0), SPECIAL)
        self.assertEqual(sort(1, 1, 1_000_000, 0), SPECIAL)

    def test_input_validation_types(self):
        with self.assertRaises(ValueError):
            sort("big", 1, 1, 1)
        with self.assertRaises(ValueError):
            sort(1, None, 1, 1)
        with self.assertRaises(ValueError):
            sort(1, 1, 1, float("nan"))
        with self.assertRaises(ValueError):
            sort(1, 1, 1, float("inf"))

    def test_input_validation_negatives(self):
        with self.assertRaises(ValueError):
            sort(-1, 1, 1, 1)
        with self.assertRaises(ValueError):
            sort(1, -1, 1, 1)
        with self.assertRaises(ValueError):
            sort(1, 1, -1, 1)
        with self.assertRaises(ValueError):
            sort(1, 1, 1, -0.01)

if __name__ == "__main__":
    unittest.main()
