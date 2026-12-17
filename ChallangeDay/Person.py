
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age, weight, height):
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height

    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    @abstractmethod
    def get_bmi_category(self):
        pass

class Adult(Person):
    def __init__(self, name, age, weight, height):
        super().__init__(name, age, weight, height)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 18.5:
            return "Underweight"
        elif bmi < 18.5 <= bmi < 24.9:
            return "Normal weight"
        elif bmi < 24.9 <= bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"


class Child(Person):
    def __init__(self, name, age, weight, height):
        super().__init__(name, age, weight, height)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 14:
            return "Underweight"
        elif bmi < 19:
            return "Normal weight"
        elif bmi < 25:
            return "Overweight"
        else:
            return "Obese"


A1 = Adult("Ana", 23, 170, 1.75)

print(A1.name, A1.calculate_bmi())
print(A1.get_bmi_category())

C1 = Child('Ari',13,)
















