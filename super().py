#================================ super() function ==============================================================

"""

super() function parent class ના method અથવા constructor call કરવા માટે use થાય છે.
તે parent class ને direct name વગર access કરે છે.
તે inheritance માં use થાય છે.
તે method overriding માં મદદ કરે છે.
તે MRO maintain કરે છે.
તે duplicate code ઘટાડે છે.




"""

print("exmples 1 --- ")

class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        super().show()
        print("B")

b=B()
b.show()