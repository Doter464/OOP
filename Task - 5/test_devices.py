import unittest
from main import Device, Smartphone, Cart


class TestDevice(unittest.TestCase):
    def test_discount(self):
        d = Device("Test", 100, 10, 12)
        d.apply_discount(10)
        self.assertEqual(d.price, 90)


class TestCart(unittest.TestCase):
    def test_add(self):
        d = Device("Test", 100, 10, 12)
        cart = Cart()
        cart.add_device(d, 2)
        self.assertEqual(cart.get_total_price(), 200)


if __name__ == "__main__":
    unittest.main()