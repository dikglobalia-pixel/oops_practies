#==================================== encapsulation =========================================

"""
Encapsulation એ concept છે જેમાં data અને methods ને એક unit (class) માં રાખવામાં આવે છે.
તે direct access ને restrict કરે છે.
Data private variables થી protect થાય છે.
Access methods (getter/setter) થી થાય છે.
તે security અને structure સુધારે છે.
તે OOP નો main concept છે.


Capsule → અંદર શું છે દેખાતું નથી
ATM → અંદર શું થાય છે ખબર નથી
Car → engine hidden

Production માં encapsulation data protect કરવા માટે છે.
તે direct change અટકાવે છે.
તે only required methods expose કરે છે.
તે bugs ઓછા કરે છે.
તે APIs અને backend માં use થાય છે.
તે scalable system બનાવે છે.

Production માં encapsulation data protect કરવા માટે છે.
તે direct change અટકાવે છે.
તે only required methods expose કરે છે.
તે bugs ઓછા કરે છે.
તે APIs અને backend માં use થાય છે.
તે scalable system બનાવે છે.

"""

print("encapsulation  exmnples : 1")

class Test:
    def __init__(self):
        self.__age=20
    #@property
    def get_age(self):
        return self.__age
    def set_age(self,values):
        self.__age=values
        return self.__age

c = Test()

print(c.get_age)
print(c.set_age(25))
print()


#================================================= @property ========================================

"""

@property method ને getter માં convert કરે છે.
તે method ને variable જેમ access કરવા દે છે.
તે private data safely read કરવા માટે છે.
તે method complexity hide કરે છે.
તે encapsulation maintain કરે છે.
તે code simple બનાવે છે.

read-only data જોઈએ
clean syntax જોઈએ
private data access કરવું હોય



"""
class Bank:

    def __init__(self):
        self.__balance=1000

    @property
    def balancw_show(self):
        return self.__balance
    
b=Bank()
print(b.balancw_show) #no used print(b.balancw_show)

#========================= @x.setter (Setter) ========================
"""
@x.setter property માટે setter method બનાવે છે.
તે private variable update કરવા માટે છે.
તે validation સાથે data change કરે છે.
તે wrong data અટકાવે છે.
તે @property સાથે કામ કરે છે.
તે controlled access આપે છે.


value change કરવા માટે
👉 safe update

"""

class Bank:
    def __init__(self):
        self.__balance = 1000
    
    @property
    def get_balance(self):
        return self.__balance
    @get_balance.setter
    def set_balance(self,amount):
        self.__balance = amount
        return self.__balance

b=Bank()
b.set_balance=2000
print(b.get_balance)

print("------------------------------")
class Bank:

    def __init__(self):
        self.__balance = 1000

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount > 0:
            self.__balance = amount
            return self.__balance

b = Bank()
b.balance = 5000   # setter called
print(b.balance)
