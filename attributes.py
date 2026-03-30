class Student:

    def __init__(self,name,age):
        self.name=name
        self.age = age


s1=Student("Divyesh",26)
print(s1.name,s1.age)
print("=============================================================================")
print("exmples 2 -----------------------------------------------------")
print("=============================================================================")

class Student:

    school="ABC school"

    def __init__(self,name,age):
        self.name=name
        self.age =age

s1=Student("Ruhal",22)
print(s1.name)
print(s1.age)
print(s1.school)

print("=============================================================================")
print("exmples 3 -----------------------------------------------------")
print("=============================================================================")

class BankAccount:

    def __init__(self,name,balnce):
        self.name=name
        self.balnce=balnce

acc=BankAccount ("rahul",70000)
print(acc.balnce)
acc.balnce=780000
print(acc.balnce)


print("=============================================================================")
print("------------------------------ Local Variables ------------------------------")
print("=============================================================================")

"""
Local variables એ variables છે જે function અથવા method અંદર define થાય છે.
તે માત્ર function execute થાય ત્યાં સુધી જ exist કરે છે.
Function પૂર્ણ થાય પછી local variables destroy થાય છે.
તે function બહાર access કરી શકાતાં નથી.
Local variables temporary data store કરવા માટે ઉપયોગ થાય છે.
આ memory usage ઓછું રાખે છે.
"""
c=10        
def sun():
    global c
    c=100
    name="raj"
    age=22
    print(c)

    print(name,age)

sun()
print(c)

def calu(a,b):
    c=a*b

    return c

print(calu(25,2))

