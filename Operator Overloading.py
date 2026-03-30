# ============================================= Operator Overloading ===========================================

"""
perator Overloading નો અર્થ છે કે *operator (+, -, ) ને custom object માટે special meaning આપવું.
Python માં operators special method (dunder method) સાથે જોડાયેલા હોય છે.
+ operator __add__() method call કરે છે.
તે object ને built-in type જેવી behavior આપે છે.
તે code readable બનાવે છે.
તે compile-time polymorphism નો ભાગ છે (concept મુજબ).




"""

class Number:
    def __init__(self,value):
        self.value = value

    def __add__(self,other):
        return self.value + other.value
    def __sub__(self,other):
        return self.value - other.value
    
n1= Number(10)
n=Number(20)

print(n1-n)

class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __add__(self,other):
        return Vector(self.x + other.x, self.y+ other.y)
    
v1=Vector(5,2)
v2=Vector(3,2)

result=v1+v2

print(result.x,result.y)

print("------------------ exmples : 3 -------------------------")

class Money:
    def __init__(self,amount):
        self.amount =amount

    def __add__(self,other):
        return Money(self.amount + other.amount)
    
    def __str__(self):
        return f"${self.amount}"
    
m1=Money(100)
m2=Money(200)

print(m1+m2)