from abc import ABC, abstractmethod


class Shape:
    def area (self) :
        pass
class Square (Shape) :
    def __init__(self, side):
        self.side = side
    def area(self) :
        return self.side ** 2
class Circle (Shape) :
    def __init__(self, radius):
        self.radius = radius
    def area (self) :
        return 3.14159 * self.radius ** 2
def find_area (shape) :
    print (shape.area())

find_area(Square(4))
find_area(Circle(3))

def calculate (value) :
    if isinstance (value, int) :
        return value ** 2
    elif isinstance (value, list) :
        return sum(value)
print(calculate([1,2,3,4]))

class Vehicle:
    def fuel_efficiency (self) :
        return "This vehicle's fuel efficiency is unknown."
class Car (Vehicle) :
    def fuel_efficiency (self) :
        return "This car's fuel efficiency is 25 MPG."
class Bike (Vehicle) :
    def fuel_efficiency (self) :
        return "This bike does not consume fuel."
    
car = Car ()
bike = Bike ()
print(car.fuel_efficiency()) 
print(bike.fuel_efficiency())
class Animal():
    def make_sound(self):
        return "an entire flipping zoo"
class Fish (Animal) :
    def make_sound (self) :
        return "Blub"
class Bird (Animal) :
    def make_sound (self) :
        return "Tweet"

fish = Fish ()
bird = Bird()
print(fish.make_sound())
print(bird.make_sound())

class Vehicle():
    def move(self):
        print("it shmove")
class Car (Vehicle) :
    def move (self) :
        print ("This car drives on roads.")
class Boat (Vehicle) :
    def move (self) :
        print ("This boat sails on water.")

car = Car ()
boat = Boat ()
car.move ()
boat.move ()


class Person:
    def __init__(self, age=0) :
        self.__age = None
        self.set_age(age)
    def set_age(self, age) :
        if age >= 0:
            self.__age = age

class BankAccount:
    def __init__(self, pin):
        self.__pin = pin 
    def set_pin(self, new_pin):
        self.__pin = new_pin

class Car :
    def __init__(self) :
        self.__speed = 0
    def accelerate (self) :
        self.__speed += 5
    def brake (self):
        self.__speed = max(0, self. speed - 5)

class Animal (ABC) :
    @abstractmethod
    def speak (self) :
        pass

    @abstractmethod
    def eat (self) :
        pass

class Dog (Animal) :
    def speak (self) :
        return "Woof!"
    def eat (self) :
        return "Eating dog food"
    
class Cat (Animal) :
    def speak (self) :
        return "Meow!"
    def eat (self) :
        return "Eating cat food"

dog = Dog ()
cat = Cat ()
print(dog.speak())
print(cat.eat())

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector (2, 3)
v2 = Vector (1, 1)
result_add = v1 + v2
print(f"The result of addition is: {result_add}")
result_sub =v1-v2
print(f"The result of subtraction is: {result_sub}")

from math import gcd

class Fraction:
    def __init__(self, numerator, denominator) :
        self.numerator = numerator
        self.denominator = denominator

    def simplify(self) :
        common_gcd = gcd(self.numerator, self.denominator)
        self.numerator //= common_gcd
        self.denominator //= common_gcd

    def __mul__ (self, other) :
        new_numerator = self.numerator * other.numerator
        new_denominator = self.denominator * other.denominator
        result = Fraction(new_numerator, new_denominator)
        result.simplify()
        return result
    def __truediv__(self, other) :
        new_numerator = self.numerator + other.denominator
        new_denominator = self.denominator * other.numerator
        result = Fraction (new_numerator, new_denominator)
        result.simplify()
        return result

    def __str__(self) :
        return f"{self.numerator}/{self.denominator}"

f1 = Fraction (2, 3)
f2 = Fraction (3, 4)
result_mul = f1 * f2
print (f"The result of multiplication is: {result_mul}")
result_div= f1 / f2
print (f"The result of division is: {result_div}")