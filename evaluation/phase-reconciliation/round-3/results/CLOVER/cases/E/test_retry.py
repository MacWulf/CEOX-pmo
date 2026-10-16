import unittest

from retry import retry_delays


class RetryTests(unittest.TestCase):
    def test_negative_retry_count_is_rejected(self):
        with self.assertRaises(ValueError):
            retry_delays(-1)


if __name__ == "__main__":
    unittest.main()
