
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
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"


class Child(Person):
    def __init__(self, name, age, weight, height):
        super().__init__(name, age, weight, height)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 14:
            return "underweight"
        elif bmi < 19:
            return "Normal weight"
        elif bmi < 25:
            return "Oveweight"
        else:
            return "obese"


def main():
    name = input("name: ")
    age = int(input("age:"))
    height = float(input("height"))
    weight = float(input("weight: "))

    if age < 18:
        person = Child(name, age, weight, height)
    else:
        person = Adult(name, age, weight, height)

    print("bmi:", round(person.calculate_bmi(), 2))
    print("Category", person.get_bmi_category())

if __name__ == "__main__":
    main()










