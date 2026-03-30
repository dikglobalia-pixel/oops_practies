#=============================== Hybrid Inheritance ===========================================
"""

Hybrid inheritance એ બે કે વધુ inheritance types નું combination છે.
તે single, multiple, hierarchical અથવા multilevel નો mix હોય શકે છે.
તે flexible structure બનાવે છે.
તે complex problems solve કરવા માટે use થાય છે.
તેમાં ઘણા parent અને levels હોઈ શકે છે.
તેમાં MRO સમજવું જરૂરી છે.



A
├── B
│   └── D
└── C
    └── D


Production માં hybrid inheritance નો use ઘણા functionalities combine કરવા માટે થાય છે.
તે અલગ class structure થી code reuse કરે છે.
તે scalable system બનાવે છે.
તે duplicate code ઘટાડે છે.
તે frameworks માં use થાય છે.
તે carefully design કરવું પડે છે.



"""

class Person:
    def info(self):
        print("this ois person")

class Employee(Person):
    def employee(self):
        print("this is a employee")

class Student(Person):
    def course(self):
        print("student....")

class Intern(Employee,Student):
    def intern(self):
        print("intern ...")

i=Intern()
i.intern()
i.employee()