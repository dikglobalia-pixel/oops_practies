#Constructors
"""
Constructor એ class માં એક special method છે જે object બનાવતી વખતે automatically run થાય છે.
Python માં constructor __init__() method થી define થાય છે.
તેનો મુખ્ય ઉપયોગ object ના variables ને initial value આપવાનો છે.



Constructor એટલે class નું special function.
જ્યારે આપણે class નું object બનાવીએ છીએ ત્યારે constructor automatically execute થાય છે.
Constructor નો ઉપયોગ object ની અંદરના variables (attributes) ને initial value આપવા માટે થાય છે.
એથી object બનાવ્યા પછી તરત ready થઈ જાય છે.
Constructor વગર દરેક object માટે manually values set કરવી પડે.




The main purpose of a constructor is to initialize object data automatically when the object is created.
It ensures every object starts with proper values.
Constructors reduce repetitive code when creating multiple objects.
They help enforce required parameters for object creation.
This makes programs more organized and easier to maintain.
Constructors also help maintain object consistency.
"""

"""
type of a constructor:

    Default Constructor
    Parameterized Constructor
    Non-Parameterized Constructor
    Constructor Overloading Pattern
    Constructor Chaining
    Private Constructor
    Copy Constructor Pattern
    Dynamic Constructor


"""

class database:
    def __init__(self,db_name,host,port):
        self.db_name=db_name
        self.host=host
        self.port=port

s1=database("max_db","localhost","8000")


"""
=========================================================== Default Constructor ===========================================

A Default Constructor એ એવો constructor છે જે parameters લેતો નથી.
Python માં __init__() method માં માત્ર self હોય તો તેને default constructor કહેવાય.
તે object ને default values સાથે initialize કરે છે.
જ્યારે object બનાવતી વખતે external data જરૂરી ન હોય ત્યારે તેનો ઉપયોગ થાય છે.
આ object creation ને simple બનાવે છે.
અને object ને predefined state માં રાખે છે.


"""

class config:
    def __init__(self):
        self.db_name="maxc"
        self.host="localhost"
    def access(self):
        print("connect in this database",self.db_name)

s=config()
s.access()

"""
=========================================================== Parameterized Constructor ===========================================

Parameterized constructor એ એવો constructor છે જે parameters સ્વીકાર કરે છે.
Object બનાવતી વખતે values આપી શકાય છે.
આ object creation ને flexible બનાવે છે.
દરેક object અલગ values રાખી શકે છે.
Real-world systems માં તેનો વધારે ઉપયોગ થાય છે.

"""

class Product:

    def __init__(self,name,price):
        self.name=name
        self.price=price

p=Product("Laptop",50000)



"""
Constructor Execution Flow

=========================================================== Constructor Execution Flow ===========================================

Constructor execution flow એ સમજાવે છે કે Python object કેવી રીતે step-by-step create કરે છે.
Object બનાવતી વખતે Python internally ઘણી operations કરે છે.
સૌપ્રથમ Python object માટે memory allocate કરે છે.
પછી Python __new__() method call કરે છે.
આ method object create કરે છે.
પછી __init__() constructor run થાય છે.
છેલ્લે object variable reference ને assign થાય છે.

Object Creation Process

Step 1 → Class Called
Step 2 → __new__() method executed
Step 3 → Memory allocated
Step 4 → Object created
Step 5 → __init__() constructor executed
Step 6 → Object initialized
Step 7 → Object reference returned

"""


class Student:
    def __init__(self,name,roll,age):
        print("init started")
        self.name=name
        self.roll=roll
        self.age=age
        print("init is call end")

s=Student("ok",22,21)

"""
Program start
      │
      ▼
Student("Rahul",20)
      │
      ▼
__new__() executed
      │
      ▼
Memory allocated
      │
      ▼
__init__(self,name,age)
      │
      ▼
Attributes assigned
      │
      ▼
Object ready
"""
#========================================================================================================================

"""


=========================================================== . What is __new__ Method ===========================================

| Feature      | `__new__`          | `__init__`        |
| ------------ | ------------------ | ----------------- |
| Purpose      | create object      | initialize object |
| Called       | first              | second            |
| Return value | must return object | returns None      |
| Type         | class-level        | instance-level    |
| Usage        | advanced           | common            |


Normally __new__ જરૂરી નથી.
Python automatic object બનાવે છે.
પરંતુ advanced cases માં object creation control કરવું પડે છે.
ત્યારે __new__ ઉપયોગ થાય છે.

"""
#=========================================================================================================================
#=========================================================================================================================

"""
Constructor Overloading
=========================================================== Constructor Overloading ===========================================


Constructor overloading એટલે class માં multiple constructors હોવા.
આ constructors અલગ અલગ parameters સાથે object create કરવાની permission આપે છે.
Java અને C++ જેવી languages માં multiple constructors define કરી શકાય છે.
Python માં direct constructor overloading support નથી.
Python માં default arguments, *args, અને **kwargs નો ઉપયોગ કરીને constructor overloading simulate કરવામાં આવે છે.
આ technique class ને flexible અને reusable બનાવે છે.

# why used

Constructor overloading ત્યારે જરૂરી બને છે જ્યારે object different input data થી create કરવો હોય.
Real-world systems માં class ને different parameters accept કરવા પડે છે.
Example: user object ક્યારેક માત્ર name સાથે create થાય છે.
અને ક્યારેક name, email, age સાથે create થાય છે.
Constructor overloading code ને clean અને maintainable બનાવે છે.


#Purpose

Constructor overloading નો મુખ્ય purpose છે object creation ને flexible બનાવવું.
Different parameters સાથે object create કરી શકાય.
આ code readability improve કરે છે.
અને unnecessary methods ઘટાડે છે.



Program
   │
   ▼
Class called
   │
   ▼
__init__ constructor executed
   │
   ▼
Python checks arguments
   │
   ▼
Logic decides initialization path
   │
   ▼
Object attributes assigned




"""
print("----")
class Student:

    def __init__(self,name=None,age=None):
        
        if name and age:
            print("Name:",name,"age",age)
        elif name:
            print("Name:", name)
        
        else:
            print("empty student")

s1=Student()
s1=Student("rahul")
s1=Student("bhu",22)

print("exmples-2 product")

class Product:
    def __init__(self,*args):
        if len(args)==1:
            self.name=args[0]

        elif len(args)==2:
            self.name=args[0]
            self.age=args[1]
        else:
            print("empty this all string")
        
# s1=Product()
s2=Product("raj")
s3=Product("hp","25")


"""
Constructor Manually


=========================================================== Constructor Manually ===========================================

Constructor manually call કરવું એટલે __init__ method ને explicit રીતે call કરવું.
Normally object create થાય ત્યારે Python constructor automatically run કરે છે.
પણ developer existing object ઉપર constructor manually call કરી શકે છે.
આથી object ફરીથી initialize થઈ શકે છે.
આ technique advanced cases માં ઉપયોગ થાય છે.

#Normal Constructor Flow

    ClassName()
   │
   ▼
__new__()
   │
   ▼
object created
   │
   ▼
__init__()
   │
   ▼
object initialized

# Manual Constructor Call Flow

object already exists
      │
      ▼
obj.__init__()
      │
      ▼
object attributes reinitialized

--------------------------

Why Call Constructor Manually

Object ફરીથી initialize કરવો

Object values reset કરવી

Inheritance control કરવું

Framework lifecycle control

Existing object reuse કરવો


"""


print("examples 1")

class Product:
    def __init__(self,name, price):
        self.name=name
        self.price=price
        print(f"product {self.name} of price {self.price}")

s1=Product("leptop",800000)
s1.__init__("Hp",40000)


print("------------------exmples 2 ------------------")

class Books:

    def __init__(self,name):
        self.name=name

        print("Books contrsctur")
    
class seller(Books):
    def __init__(self,name,price):
        Books.__init__(self,name)

        self.price=price
        print("seller comstratur")


s=seller("adm",2154)


# Destructor

"""

=========================================================== Constructor Manually ===========================================

Destructor જરૂરી છે કારણ કે object ઘણા વખત external resources use કરે છે.
Example: file, database connection, network connection.
જો આ resources release ન થાય તો memory leak થઈ શકે છે.
Destructor object destroy થાય ત્યારે cleanup કરે છે.


Destructor નો મુખ્ય purpose છે resource cleanup.
તે system resources release કરે છે.
આ memory leak અટકાવે છે.
અને object lifecycle manage કરવામાં મદદ કરે છે.


3 why used 
file close કરવા

database connection close કરવા

network connection release કરવા

temporary data cleanup કરવા


Program starts
      │
      ▼
Object created
(Constructor runs)
      │
      ▼
Object used
      │
      ▼
Reference count becomes zero
      │
      ▼
Garbage collector runs
      │
      ▼
Destructor (__del__) executed
      │
      ▼
Memory released




"""
print("exmples of Destructor")

class Demo:

    def __init__(self):
        print("Constructor called")

    def __del__(self):
        print("Destructor called")

obj = Demo()
del obj