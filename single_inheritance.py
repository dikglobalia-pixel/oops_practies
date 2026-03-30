# =========================== single inheritance ==================================================

"""
Single inheritance એ inheritance નો type છે જેમાં એક child class એક parent class પાસેથી inherit કરે છે.
તે સૌથી simple type છે.
Child class parent ના properties અને methods access કરી શકે છે.
તે code reuse માટે મદદ કરે છે.
તે clean structure આપે છે.
તે production માં પણ use થાય છે.

1 parent → 1 child

Production માં single inheritance ત્યારે use થાય છે જ્યારે એક class એક base class ને extend કરે છે.
તે system simple રાખે છે.
તે complexity ઘટાડે છે.
તે predictable behavior આપે છે.
તે API અને models માં use થાય છે.
તે સૌથી વધુ use થતો type છે.


તે parent class નો code reuse કરવા માટે છે.
તે easy extension માટે છે.
તે duplicate code ઘટાડે છે.
તે simple structure આપે છે.
તે debugging સરળ બનાવે છે.
તે clean hierarchy આપે છે.

તે code simple રાખે છે.
તે complexity ઘટાડે છે.
તે readability વધારશે.


| Type         | Structure | Use Case          |
| ------------ | --------- | ----------------- |
| Single       | 1 → 1     | simple systems    |
| Multiple     | many → 1  | multiple features |
| Multilevel   | chain     | layered logic     |
| Hierarchical | 1 → many  | shared base       |
| Hybrid       | mix       | complex systems   |



"""

# exmples 1
print(" exmples number 1 :  Bank system")

class BanckAccount:
    banck_name="ABC Bank"
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amt):
        self.balance+= amt
        
        print(f"deposit is successfully{self.banck_name}: balance:{self.balance},deposit amount:{amt}\n,accoundy owner:{self.name}")

    def show_blance(self):
        print(f"you banxk{self.banck_name},availble banlance {self.balance} ,owen name:{self.name}")

class SavingAccount(BanckAccount):

    def added_intersert(self):
        intrest=self.balance *0.05
        self.balance += intrest

        print(f"you intersted{intrest}, toatal banlance{self.balance}, owner name:{self.name}")


s=SavingAccount("rajesh",2500)
s.show_blance()
print("--------------------")
s.deposit(500)
print("--------------------")
s.show_blance()
print("--------------------")
s.added_intersert()
print("--------------------")
s.show_blance()

# exmplems Employee Management System
print("===========================================================================================================")
print("------------------------------------- Employee Management System ------------------------------------------")
print("===========================================================================================================")

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def show_details(self):
        print(f"emplyee name{self.name}  salary:{self.salary}")

class Developer(Employee):

    def __init__(self, name, salary,dept):
        super().__init__(name,salary)
        self.dept=dept

    def show_details(self):
        print(f"developer name:{self.name},salary:{self.salary},departments: {self.dept}")

d=Employee("rajesh",20005)
d.show_details() 
print("=================================================")
s=Developer("manish",5402510541056,"diploma")
s.show_details()