import unittest

from shipping import qualifies


class ShippingTests(unittest.TestCase):
    def test_shipping_threshold(self):
        self.assertFalse(qualifies(49))
        self.assertTrue(qualifies(51))

    def test_exactly_50_dollars_qualifies(self):
        self.assertTrue(qualifies(50))
