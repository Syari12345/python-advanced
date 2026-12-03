class Vehicle:
    def __init__(self,color,year_of_production,brand):
        self.color=color
        self.year_of_production = year_of_production
        self.brand = brand
        
        
    def accelerate(self):
        return f"{self.brand} - Moves forward"
    
    
class ElectricCar(Vehicle)
    def __init__(self,color,year_of_production,brand,battery_capacity):
        super().__init__(color,year_of_production,brand)
        self.battery_capacity=battery_capacity

    def accelerate(self):
            print(f"{super().accelerate()} , powered by battery")
            

class SUV(Vehicle):
    def __init__(self, color,year_of_production, brand,is_44):
        super().__init__()