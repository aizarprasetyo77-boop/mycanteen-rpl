import unittest
from src.cart import Cart, CartItem
from src.discounts import PercentageDiscount


class TestCart(unittest.TestCase):
    def test_total_with_percentage_discount(self) -> None:
        cart = Cart(strategy=PercentageDiscount(10))
        cart.add_item(CartItem(name="Nasi Goreng", price=20000, qty=2))
        self.assertEqual(cart.total(), 36000)

    def test_total_never_negative(self) -> None:
        cart = Cart(strategy=PercentageDiscount(150))
        cart.add_item(CartItem(name="Es Teh", price=5000, qty=1))
        self.assertEqual(cart.total(), 0)


if __name__ == "__main__":
    unittest.main()
