import unittest
from ..impl.unit_1124 import apply

class UnitTests(unittest.TestCase):
    def test_valid(self):
        result = apply("key", "value")
        self.assertEqual(result.key, "key")
    def test_empty_key(self):
        with self.assertRaises(ValueError):
            apply("", "value")
    def test_empty_value(self):
        with self.assertRaises(ValueError):
            apply("key", "")

if __name__ == "__main__":
    unittest.main()
