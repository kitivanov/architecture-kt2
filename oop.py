from abc import ABC, abstractmethod

PROMO_DISCOUNT = {
    '2026': 26,
    'NEW_YEAR': 10,
}

class Product(ABC):
    """
    Базовый абстрактный класс товара.

    Определяет общий интерфейс для всех типов товаров.
    Все товары должны уметь возвращать свою цену.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @abstractmethod
    def get_price(self) -> float:
        """
        Возвращает финальную стоимость товара.
        """
        pass


class PhysicalProduct(Product):
    """
    Физический товар.
    """

    def get_price(self) -> float:
        return self.price


class DigitalProduct(Product):
    """
    Цифровой товар (например, книга, ключ, подписка).
    """

    def __init__(self, name: str, price: float, digital_key: str):
        super().__init__(name, price)
        self.digital_key = digital_key

    def get_price(self) -> float:
        return self.price


class PromoCode:
    """
    Промокод для применения скидки к общей сумме заказа.
    """

    def __init__(self, code: str):
        self.code = code

    def apply(self, total: float) -> float:
        """
        Применяет скидку к итоговой сумме.
        """
        if self.code in PROMO_DISCOUNT:
            return total * (1 - PROMO_DISCOUNT[self.code] / 100)
        return total


class Cart:
    """
    Корзина пользователя.

    Отвечает за хранение товаров и расчет общей стоимости.
    """

    def __init__(self, promo: PromoCode | None = None):
        self.items: list[Product] = []
        self.promo = promo

    def add_product(self, product: Product):
        """Добавляет товар в корзину."""
        self.items.append(product)

    def get_total(self) -> float:
        """
        Считает итоговую стоимость всех товаров
        с учетом промокода (если он есть).
        """
        total = sum(item.get_price() for item in self.items)

        if self.promo:
            total = self.promo.apply(total)

        return total


class Order:
    """
    Заказ, созданный на основе корзины.
    """
    def __init__(self, cart: Cart):
        self.cart = cart
        self.status = "created"

    def checkout(self) -> str:
        """
        Оформляет заказ и фиксирует итоговую сумму.
        """
        total = self.cart.get_total()
        self.status = "paid"

        return f"Заказ оплачен. Сумма: {total}.\nТовары: {', '.join([p.name for p in self.cart.items])}"


phone = PhysicalProduct("Phone", 1000)
computer_game = DigitalProduct("cs2", 50, digital_key="ABC123-ABC123-ABC123")

promo = PromoCode('2026')

cart = Cart(promo)
cart.add_product(phone)
cart.add_product(computer_game)

order = Order(cart)

print(order.checkout())