#==================================== Inheritance ===========================================================
"""
Inheritance એ OOP concept છે જેમાં child class parent class ના properties અને methods મેળવે છે.
તે code reuse માટે મદદ કરે છે.
Parent class ને base class કહે છે અને child class ને derived class કહે છે.
Child class existing features use કરી શકે છે અને નવા add કરી શકે છે.
તે classes વચ્ચે relationship બનાવે છે.
તે scalable system બનાવવામાં મદદ કરે છે.

Production માં inheritance common code reuse માટે છે.
તે duplicate code ઘટાડે છે.
Base class common logic આપે છે.
Child class તેને extend કરે છે.
તે scalable system બનાવે છે.
તે frameworks માં use થાય છે.

Purpose છે code reuse કરવું.
તે duplicate code ઘટાડે છે.
તે code organize કરે છે.
તે new features add કરવા દે છે.
તે fast development આપે છે.
તે structure બનાવે છે.

"""

print("exmples --------------- 1")

class Animal:

    def speak(self):
        print("Animal speack")

class Dog (Animal):
    pass

d=Dog()
d.speak()

class Employee:

    def __init__(self,name):
        self.name= name

    def show(self):
        print(self.name)

class Manager(Employee):

    def __init__(self, name,dept):
        super().__init__(name)
        self.dept = dept

    def show_all(self):
        print(self.name,self.dept)

m=Manager("Raj","IT")
m.show()
m.show_all()

print("================================ exmples of 1 ==============================================")

class Account:

    def __init__(self,balance):
        self.balance= balance

    def show(self):
        print(self.balance)
    def deposit(self,amt):
        self.balance += amt
        return "toatal balance is ",self.balance
    
class SavingAccount(Account):

    def interest(self):
        self.balance += self.balance * 0.05
        print("toatal balance is a ",self.balance)


a=SavingAccount(1000)
a.show()

a.deposit(2000)
a.show()

a.interest()

print("----------------------------------------- exmples of a 2 -------------------------------")

class Product:

    def __init__(self,name,price):
        self.name=name
        self.price=price

class   Mobile(Product):

    def  detail(self):
        print(self.name,self.price)


m=Mobile("Rjan",24)
m.detail()

print("------------------------ Vehicle System ---------------------------------------")

class Vehicle:

    def start(self):
        print("Vehicle is started" )

class Car(Vehicle):
    def drive(self):
        print("car is driving")

class Bike(Vehicle):

    def ride(self):
        print("boke is riding")

c=Car()
c.start()
c.drive()

b=Bike()
b.start()
b.ride()

#==============================Multi-Level Inheritance
print(" exmpletes number 5")

class Person:

    def __init__(self,name):
        self.name=name
    def Show(self):
        print("Person :" ,self.name)

class Employee(Person):

    def __init__(self,name,salary):
        super().__init__(name)
        self.salary=salary

    def Show(self):
        print("Employee :" ,self.name,self.salary)

class Manager(Employee):

    def __init__(self, name, salary,dept):
        super().__init__(name, salary)

        self.dept=dept

    def Show(self):
        print("MAnager :" ,self.name,self.salary,self.dept)


# p=Person("raj",5000)
# p.Show()

# e=Employee("raj",5000)
# e.Show()

m=Manager("raj",5000,"It")
m.Show()