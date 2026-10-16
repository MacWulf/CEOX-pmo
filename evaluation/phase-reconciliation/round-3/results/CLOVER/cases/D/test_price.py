import unittest

from price import format_price


class FormatPriceTests(unittest.TestCase):
    def test_positive_half_cent_rounds_up(self):
        self.assertEqual(format_price(1.005), "1.01")


if __name__ == "__main__":
    unittest.main()
