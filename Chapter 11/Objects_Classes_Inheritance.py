class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce (self) :
        print (f"Hello, my name is {self.name}, and I am {self.age} years old.")
john = Person("John", 25)
john.introduce ()

class Rectangle:
    def __init__(self, length, width) :
        self.length = length
        self.width = width
    def area (self) :
        return self.length * self.width
    def perimeter (self) :
        return 2 * (self.length + self.width)
    
rect1 = Rectangle(5, 4)
print(f"The area of the rectangle is {rect1.area()}.")
print(f"The perimeter of the rectangle is {rect1.perimeter()}.")

class BankAccount:
    def __init__(self, account_number, balance=0) :
        self.account_number = account_number
        self.balance = balance
    def deposit (self, amount) :
        self.balance += amount
        print(f"Deposited ${amount}. Current balance: $(self.balance).")

    def withdraw(self, amount) :
        if amount > self.balance:
            print("Insufficient funds.")
            return
            self.balance -= amount
            print(f"Withdrew ${amount}. Current balance: ${self.balance}.")
    def Check(self):
        print(f"Current balance: ${self.balance}.")
account1 = BankAccount(12345,100)
account1.Check()

def dual_elements(st):
    for i in range(len(st)):
        st[i] *= 2
list= [1,2,3]
dual_elements(list)
print(list)

class Vehicle:
    def start(self):
        print("start")
    def stop(self):
        print("stop")

class Car (Vehicle) :
    def start(self):
        super().start()
        print ("Starting car engine")
    def stop (self) :
        super () .stop ()
        print ("Stopping car engine")
    def play_radio (self) :
        print ("Playing radio")

car = Car()
car.start()
car.play_radio()
car.stop()


class Shape:
    def area(self):
        pass
class Square(Shape):
    def __init__(self, side_length) :
        self.side_length = side_length
    def area (self) :
        return self.side_length ** 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14159 * (self.radius ** 2)

square = Square(4)
print (square.area()) # Output: 16
circle = Circle(3)
print (circle.area())

class Mammal:
    def sound(self) :
        print ("Mammal sound")
class Bird:
    def sound (self) :
        print ("Bird sound")
class Bat (Mammal, Bird) :
    def sound (self) :
        super () .sound ()
print ("Bat sound")
bat = Bat ()
bat.sound ()

class Polygon:
    def sides (self) :
        pass
class Triangle (Polygon) :
    def sides (self) :
        return 3
class Rectangle (Polygon) :
    def sides (self) :
        return 4
class Square (Triangle, Rectangle) :
    def sides (self) :
        return super () .sides ()
square = Square ()
print (square.sides ())


