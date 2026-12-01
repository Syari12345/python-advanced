class Person:
    def __init__(self, name, age, g, height, weight):
        self.name:str=name
        self.age:int=age
        self.gender:str=g
        self.height:float=height
        self.weight:float=weight

    def walk(self):
        print('A person acan walk with a velocity of 5km/h approximately!')

    def eat(self):
        print('a person should eat three times a day!')
        self.weight+=0.5

    def sleep(self)
        print('A person should sleep about 8 hours a day with lights of')


p1=Person('Syari',16,"Male",1.78,58.0)
p1.walk()
print(p1.weight)
p1.eat()
print(p1.weight)





