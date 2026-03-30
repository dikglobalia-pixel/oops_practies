#====================================  Hierarchical inheritance =====================================

"""
Hierarchical inheritance એ inheritance નો type છે જેમાં ઘણા child classes એક જ parent class પાસેથી inherit કરે છે.
તેમાં એક base class ઘણા classes સાથે share થાય છે.
દરેક child class parent ના methods access કરી શકે છે.
તે code reuse વધારે છે.
તે similar classes ને organize કરે છે.
તે real-world માં use થાય છે.

        A
      /   \
     B     C


Production માં hierarchical inheritance ત્યારે use થાય છે જ્યારે ઘણા classes ને common functionality જોઈએ.
Base class common logic આપે છે.
Child classes અલગ રીતે extend કરે છે.
તે duplicate code ઘટાડે છે.
તે code organize કરે છે.
તે scalable design આપે છે.





"""

class Employee:
    def __init__(self,name):
        self.name=name

    def show(self):
        print(self.name)

class Developer(Employee):
    def code(self):
        print("coding ...")
class Manager(Employee):
    def manager(self):
        print("manaing ...")

d=Manager("Raj")
d.manager()
d.show()

m=Developer("lkosbn")
m.code()
m.show()