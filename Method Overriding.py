#============================================== Method Overriding ======================================================================

"""
Method Overriding નો અર્થ છે કે child class parent class ના method ને પોતાની રીતે redefine કરે છે.
method નું નામ parent અને child બંનેમાં same હોય છે.
તે runtime પર behavior બદલવા દે છે.
તે runtime polymorphism નો ભાગ છે.
Python object પ્રમાણે method call કરે છે.
તે parent class બદલ્યા વગર behavior change કરે છે.


Production માં method overriding base class ને customize કરવા માટે વપરાય છે.
તે existing code reuse કરે છે અને behavior change કરે છે.
તે frameworks અને APIs માં વપરાય છે.
તે runtime પર dynamic behavior આપે છે.
તે flexible system બનાવે છે.
તે duplication ઘટાડે છે.

"""

class Animal:
    def sound(self):
        print("animal sound .. .. .. . .")

class Dog(Animal):
    def sound(self):
        print("brak")

class Cat(Animal):
    def sound(self):
        print("MEou")


d=Dog()
d.sound()

print(" Exmples 2 : -------------------------------  2  ----------------------------")
class Employee:
    def calculate_salary(self):
        print("calculate employee salary")

class Fulltimesalary(Employee):
    def calculate_salary(self):
        print("full time employee salary is a 34000")

class Parttimeemployee(Employee):
    def calculate_salary(self):
        print("part time employee salary 20000")

class Freelancer(Employee):
    def calculate_salary(self):
        print("Freelancer swalary is a 80000")

def calaclated_paro(mat):
    mat.calculate_salary()

emp=[Employee(),Fulltimesalary(),Freelancer(),Parttimeemployee()]
for i in emp:
    calaclated_paro(i)