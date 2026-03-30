#====================== Constructor inheritance =========================================

"""

Constructor inheritance એટલે child class parent class ના constructor (__init__) ને use કરે છે.
Python માં constructor automatically inherit થતો નથી જો child પોતાનો constructor લખે.
parent constructor call કરવા માટે super() use થાય છે.
તે parent initialization run કરે છે.
તે inherited variables set કરે છે.
તે inheritance માં use થાય છે.

"""

class A:
    def __init__(self):
        print("A")

class B(A):
    def __init__(self):
        super().__init__()
        print("B")

class C(A):
    def __init__(self):
        super().__init__()
        print("C")
class D(B,C):
    def __init__(self):
        super().__init__()
        print("D")

d=D()
