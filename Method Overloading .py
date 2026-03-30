#===================== Method Overloading ==============================

"""

Method Overloading નો અર્થ છે કે એક જ નામના ઘણા method અલગ parameters સાથે બનાવવું.
ઘણા programming language માં arguments પ્રમાણે method અલગ રીતે કામ કરે છે.
પણ Python માં સાચું method overloading support નથી.
Python માં તેને *default arguments અથવા args દ્વારા implement કરવામાં આવે છે.
તે code ને clean અને readable બનાવે છે.
તે compile-time polymorphism નો ભાગ છે (concept પ્રમાણે).




Method Overloading means defining multiple methods with the same name but different parameters.
In many programming languages, it allows methods to behave differently based on arguments.
However, Python does not support true method overloading directly.
Instead, Python achieves it using default arguments or variable-length arguments (*args).
It helps in writing clean and readable code.
It is considered a form of compile-time polymorphism (conceptually).







"""

# class Student:
#     def intern(self,name):
#         print("players:",name)

#     def intern(self,name,dept):
#         print("players name:",name)
#         print("depart",dept)

#     def intern(self,name,dept,salary):
#         print("name",name)
#         print("dept",dept)
#         print("salary",salary)


# s=Student()
# s.intern("raj","r",4544)

# this is a not support in method overload in python but we can used **args,**kargs

print("------------------------------------------------exmples 1 --------------------------------------")

class Calculator:
    def add(self,*args):
        return sum(args)
    
c=Calculator()
print(c.add(1,2))
print(c.add(2,3,4,5,6,7))

print("---------------------------------------- exmples 2 ----------------------------------------------")


class Calcculator:
    def add(self ,*args):
        if all(isinstance(i,int) for i in args):
            return sum(args)
        elif all(isinstance(i,str) for i in args):
            return "".join(args)
        else:
            return "Invalid Input"
    
c= Calcculator()

print(c.add(1,2,3))
print(c.add("a","b","c"))
print(c.add("a","b","c",7))


print("----------------- exmples 3 -----------------------------")

class Login:
    def login(self,username=None ,email=None,phone=None):
        if username and email:
            return f"Login with username {username} and email {email}"
        elif phone:
            return f"Login with phone"
        else:
            return "invalid login"
        

l= Login()

print(l.login(username="rahul",email="rahul@gmail.com"))
print(l.login(phone="987654252154"))

print("===================== exmples 4 =================================")

class PriceCalculator:
    def calculate(self , price ,tax=0,discount=0):
        final_price = price + (price * tax /100) - (price * discount / 100)

        return final_price
    
p = PriceCalculator()

print (p.calculate(1000))
print(p.calculate(1000,tax=18))
print(p.calculate(1000,tax=18,discount=10))