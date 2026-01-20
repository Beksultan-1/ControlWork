# class Person:
#     def __init__(self, name, _age):
#         self.name = name
#         self._age = _age
#     def set_age(self, age):
#         if 1< age < 100:
#             self.age = age
#
#     def get_age(self, age):
#         return print(age)
# p = Person("John", 36)
# p.set_age(25)
# print(p.get_age(25))
# p.set_age(-5)
# ######################################################################
# class Animal:
#     def __init__(self, name, voice):
#         self.name = name
#         self.voice = voice
#     def speak(self, name, voice):
#         return print(name, voice)
# dog = Animal(name="Dog", voice="woof")
# cat = Animal(name="Cat", voice="meow")
#
# print(dog.speak(name="Dog", voice="woof"))
# print(cat.speak(name="Cat", voice="meow"))
######################################################################
# class Vehicle:
#     def __init__(self, name):
#         self.name = name
#
#     def move(self):
#         print(f'{self.name} is driving')
#
# class Car(Vehicle):
#     def __init__(self, make, model, year):
#
#         super().__init__(f"{make} {model}")
#         self.year = year
#
# class Bike(Vehicle):
#     def __init__(self, make, model, year):
#         super().__init__(f"{make} {model}")
#         self.year = year
#
#     def move(self):
#         print(f'{self.name} is pedaling')
#
# ford = Car('Ford', 'Mustang', 1999)
# bmx = Bike('BMX', 'F-5', 2013)
#
# ford.move()
# bmx.move()
###################################################################\
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width*self.height
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return self.radius*self.radius
square = Rectangle(5, 5)
ellipsis = Circle(9)
print(square.area())
print(ellipsis.area())