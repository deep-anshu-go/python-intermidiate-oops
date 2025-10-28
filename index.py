# Class and object
class Car:
    # Contructor (ye tab chalta hai jab object banta hai)
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    # Method (function inside class)
    def show_details(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}")

car1 = Car("Tesla", "Model S")
car2 = Car("BMW", "X5")
car1.show_details()
car2.show_details()

# Class with behavior
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# Object creation 
s1 = Student("Deepanshu", 21)
s1.greet()