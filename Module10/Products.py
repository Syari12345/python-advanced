class Product:
    def __init__(self, name, price, brand):
        self.price=price
        self.brand=brand
        self.year_of_production=year_of_production
        self.name=name



    def Price(self):
        return f"{self.name} - Price is{self.price}"


class Phone(Product):
    def __init__(self):


