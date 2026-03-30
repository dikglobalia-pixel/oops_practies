"""
============================================ Method in oops =====================================================

type of method 
1. instances method 
2. static method 
3. static method 
"""

#=========================================== Instance Method =========================================================

"""
Instance Method એ class નું method છે જે object સાથે જોડાયેલું હોય છે.
તે particular object ના data પર કામ કરે છે.
Instance method માં self પ્રથમ parameter હોય છે.
self current object ને represent કરે છે.
તે instance attributes access અને modify કરી શકે છે.
તે class attributes પણ access કરી શકે છે.

"""

class Student:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show(self):
        print(self.name,self.age)

s1 = Student("Rahul",21)
s1.show()

#=========================================== Class Method =========================================================

"""
Class method એ method છે જે class સાથે જોડાયેલો હોય છે.
તે class variables પર કામ કરે છે.
તે cls parameter લે છે, જે class ને refer કરે છે.
તે @classmethod થી define થાય છે.
તે class data modify કરી શકે છે.
તે class અથવા object થી call થાય છે.

School → બધા students માટે school change
Company → બધા employees માટે policy change
App → global setting change

Production system માં class methods shared data manage કરવા માટે use થાય છે.
તે configuration અને settings માટે ઉપયોગી છે.
તે class state control કરે છે.
તે frameworks અને APIs માં ઉપયોગ થાય છે.
તે બધા objects માં consistency રાખે છે.


"""
print("============================ examples 1 ==============================")

class Student:

    school="ABC school"

    @classmethod
    def show_schole(cls):
        print(cls.school)
Student.show_schole()


class Student:

    school="ABC school"

    def show_schole(self):
        
        print(self.school)
s1=Student()
s1.show_schole()

print("========================== exmples 2 ==============================")

class Car:
    brand= "mahidra"

    @classmethod
    def model_name(cls,name):
        print(name,cls.brand)

Car.model_name("mkl")

print("============================ exmples 3 =============================")

class Monile:
    company="oppo"

    @classmethod
    def anthor_brand(cls):
        cls.company = "poco"

    @classmethod
    def show(cls):
        print(cls.company)
Monile.anthor_brand()
Monile.show()

print("============================ exmples 4 =============================")

class Bank:
    bank_name="HDFC"

    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposite(self,amount):
        self.balance += amount
        print(self.balance , self.name,self.bank_name)

    def show_bank(self):
        print(self.bank_name)

    @classmethod
    def change_bank(cls):
        cls.bank_name="SBI"

s1=Bank("ajay",1000)
s1.deposite(500)


Bank.change_bank()
s1.show_bank()

#=====================satic method ================================================

class Student:

    def __init__(self,mark):
        self.mark=mark

    def show_mark(self):
        print(self.mark)

    @classmethod
    def school(cls):
        print("ABC school")

    @staticmethod
    def add(a,b):
        print(a+b)
s=Student(90)
s.show_mark()
Student.add(5,2)
Student.school()


print("------------")

class Test:

    def show(self):
        print("Hello")
        return self

t = Test()
t.show().show()
