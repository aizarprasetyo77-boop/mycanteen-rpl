from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, subtotal: int) -> int:
        raise NotImplementedError


class NoDiscount(DiscountStrategy):
    def apply(self, subtotal: int) -> int:
        return subtotal


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent: float) -> None:
        self.percent = percent

    def apply(self, subtotal: int) -> int:
        discounted = int(round(subtotal * (1 - self.percent / 100)))
        return max(0, discounted)
