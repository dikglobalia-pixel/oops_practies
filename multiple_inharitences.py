
#=========================== Multiple Inheritance ===================================================================

"""

Multiple inheritance એ inheritance નો type છે જેમાં એક child class ઘણા parent class પાસેથી inherit કરે છે.
તે multiple classes ના features combine કરે છે.
Child class બધા parent ના methods access કરી શકે છે.
તે code reuse વધારશે.
તે flexible design આપે છે.
પણ તે complexity વધારી શકે છે.



Production માં multiple inheritance ત્યારે use થાય છે જ્યારે એક class ને ઘણા base classes ની જરૂર હોય.
તે multiple modules નો code reuse કરે છે.
તે complex system માં useful છે.
તે flexible design આપે છે.
પણ ambiguity problem આવી શકે છે.
તે mixin pattern માં use થાય છે.

તે multiple parent classes નો code combine કરવા માટે છે.
તે reuse વધારશે.
તે complex system બનાવે છે.
તે modular design આપે છે.
તે flexibility આપે છે.
તે duplicate code ઘટાડે છે.


"""

# exmples 1 ================================
print("================================================================================================================")
print("------------------------------------------ exmples 1: Smart Device System  -------------------------------------")

class camera:
    def take_photo(self):
        print("take photo")

class Phone:
    def call(self):
        print("Calling a phone")

class smartphone(camera,Phone):
    def Use_app(self):
        print(" using all app")

s=smartphone()
s.take_photo()
s.call()
s.Use_app()
print("================================================================================================================")
print("------------------------------------------ Example 2: Employee Role System -------------------------------------")


class Employee:

    def work(self):
        print("working .......")

class Manager:
    def manager(self):
        print("manager .........")

class TechLead(Employee,Manager):
    def role(seld):
        print("Teach Lead role")

t=TechLead()
t.role()
t.manager()
t.work()

print("================================================================================================================")
print("------------------------------------------ Example 2: Employee Role System -------------------------------------")

class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(A):
    def show(self):
        print("C")

class D(B,C):
    pass

p=D()
p.show()

print("================================================================================================================")
print("------------------------------------------ Example 3     -------------------------------------")

class Base_process:
    def process(self):
        print("Process is running ")

class authe_process(Base_process):
    def process(self):
        super().process()
        print("auth process")

class Database_process(Base_process):
    def process(self):
        super().process()
        print("database is coneect")
class runing_App(authe_process,Database_process):
    def process(self):
        super().process()
        print("running -----")

r=runing_App()
r.process()