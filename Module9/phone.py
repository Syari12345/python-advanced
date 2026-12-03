class Phone:
    def __init__(self, brand, battery, price):
        self.brand: str = brand
        self.battery: int = battery
        self.price: float = price

    def show_info(self):
        print('Phone brand:', self.brand)
        print('Battery:', self.battery)
        print('Price:', self.price)


    def charge(self):
        print('The phone is charing')
        self.battery += 10


    def use_phone(self):
        print('The phnone is being used')
        self.battery -= 10


phone1 = Phone('Apple', '50', 900.0)
phone1.show_info()

phone1.charge()
print(phone1.battery)
phone1.use_phone()

print(phone1.battery)

