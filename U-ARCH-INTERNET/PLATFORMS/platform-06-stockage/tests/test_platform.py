import unittest
from src.platform import execute_atomic

class PlatformTests(unittest.TestCase):
    def test_empty_key_is_rejected(self):
        with self.assertRaises(ValueError):
            execute_atomic("", "value")

    def test_empty_value_is_rejected(self):
        with self.assertRaises(ValueError):
            execute_atomic("key", "")

    def test_replay_returns_same_result_shape(self):
        first = execute_atomic("idempotency-key", "result")
        second = execute_atomic("idempotency-key", "result")
        self.assertEqual(first, second)

    def test_result_is_replay_safe(self):
        self.assertTrue(execute_atomic("key", "value").replay_safe)

if __name__ == "__main__":
    unittest.main()
