from dataclasses import dataclass
from src.discounts import DiscountStrategy, NoDiscount


@dataclass(frozen=True)
class CartItem:
    name: str
    price: int
    qty: int

    def subtotal(self) -> int:
        return self.price * self.qty


class Cart:
    def __init__(self, strategy: DiscountStrategy | None = None) -> None:
        self.items: list[CartItem] = []
        self.strategy: DiscountStrategy = strategy or NoDiscount()

    def add_item(self, item: CartItem) -> None:
        self.items.append(item)

    def total(self) -> int:
        subtotal = sum(item.subtotal() for item in self.items)
        return max(0, self.strategy.apply(subtotal))
