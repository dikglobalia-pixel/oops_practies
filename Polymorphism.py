# =================================================== Polymorphism ==============================================================

"""

Polymorphism means “many forms” in programming.
It allows the same function or method name to behave differently based on the object or input.
In OOP, one interface can have multiple implementations.
Polymorphism improves flexibility and code reusability.
It helps write cleaner and more scalable code.
It is mainly achieved using method overriding and method overloading.
It is a core concept of Object-Oriented Programming.

Polymorphism નો અર્થ છે "ઘણા રૂપ".
એક જ function અથવા method અલગ અલગ રીતે કામ કરે.
એક interface માટે ઘણા implementations હોઈ શકે.
આ concept code ને flexible અને reusable બનાવે છે.
clean અને scalable code લખવામાં મદદ કરે છે.
method overriding અને overloading થી થાય છે.
આ OOP નો મુખ્ય concept છે.


"""

print("=========================================== Polymorphism exmples =================================")


print("-------------------------------------------- exmples number 1 -------------------------------------")

def added(a,b):
    return a+b

print(added(2,3))
print(added("A","B"))

print("-------------------------------------------- exmples number 2 -------------------------------------")

class Animal:
    def sound(self):
        print("braw....")

class Dog(Animal):
    def sound(self):
        super().sound()
        print("now..")

d=Dog()
d.sound()

print("-------------------------------------------- exmples number 3 -------------------------------------")

class Payment:
    def pay(self,amount):
            raise NotImplementedError("Subclass must implemts this method ")
    
class UPI(Payment):
     def pay(self,amount):
          print(f"UPI: pay amount :{amount}")
class Gpay(Payment):
     def __init__(self,amt):
         self.amt=amt
     def pay (self):
          print(f" GPAY :pay amount :{self.amt}")
class Paypal(Payment):
     def pay(self, amount):
          print(f"Paypal : pay amount :{amount}")

d=Paypal()
d.pay(5000)

# def process_payments(paymentd_method,amount):
#      paymentd_method.pay(amount)

# process_payments(UPI(),5000)
# -process_payments(Gpay(),15000)
print("--")
def payments_pro(payments):
     payments.pay()

payments_pro(Gpay(54000))

print("-------------------------------------------- Example 4: Notification System -------------------------------------")


import math

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,r):
        self.r=r
    def area(self):
         return math.pi * self.r * self.r
    
class Rectange(Shape):
    def __init__(self,w,h):
        self.w=w
        self.h=h

    def area(self):
         return self.w * self.h

class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h

    def area(self):
        return 0.5 * self.b * self.h

def prcess_cacluate(mathconcept):
     print(mathconcept.area())

prcess_cacluate(Triangle(5,2))
prcess_cacluate(Circle(7))



