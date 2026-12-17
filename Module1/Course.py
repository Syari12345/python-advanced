
from abc import ABC, abstractmethod


class Product:
    def __init__(self, name, stock, price):
        self.name = name
        self.stock = stock
        self.price = price

    def decrease_stock(self, number):
        if self.stock > number:
            if self.price <= 1000:
                self.stock -= number
            else:
                print("Product price should be less or equal to 1000")
        else:
            print("The number is larger than actual stock")
            self.stock -= 1


class ElectronicProduct(Product):
    def __init__(self, name, stock, price, brand, color):
        super().__init__(name, stock, price)

        self.__brand = brand
        self.__color = color

    def __getattr__(self, item):
        if item == "brand":
            return self.__brand
        elif item == "color":
            return self.__color
        else:
            return "No attributes found"

    def __setattr__(self, key, value):
        if key == "brand":
            object.__setattr__(self, '_ElectronicProduct__brand', value)

        elif key == "color":
            object.__setattr__(self, '_ElectronicProduct__color', value)

        else:
            object.__setattr__(self, key, value)

    def change_brand(self, brand):
        self.brand = brand

    @property
    def product_info(self):
        return f"{self.name}: {self.__brand} in {self.__color}"


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass


class ProductInfo(Printable):
    def __init__(self, name, brand, stock):
        super().__init__()
        self.name = name
        self.brand = brand
        self.stock = stock

    def print_info(self):
        return f"Product: {self.name}, Brand: {self.brand}, Stock: {self.stock}"


# Creating objects

p1 = ElectronicProduct(
    "Laptop",
    30,
    800,
    "HP",
    "Black"
)

print(p1.product_info)

p1.__setattr__("brand", "Dell")

print(p1.__getattr__("brand"))

p1.decrease_stock(5)

print(p1.stock)

info = ProductInfo("Laptop", "Dell", 25)

print(info.print_info())
