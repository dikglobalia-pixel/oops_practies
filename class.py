#syntex of class
class Classname:
    def __init__(self):
        pass

#exples of a class
class Student:
    def __init__(self,name):
        self.name=name
    
    def show(self):
        print(self.name)

s= Student("abhigam")
s.show()

#exmples -2
class Student:

    school = "ABC School"

    def __init__(self,name):
        self.name=name

s1=Student("Rad")
print(s1.name,s1.school)

# Banckaccount
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance += amount
        print("avalibles balance",self.balance)
    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
            print("avaliables balend")
        print("not avaliables balnces",self.balance)

    def check_balance(self):
        print(self.balance)

acc=BankAccount("erd",500)
acc.deposit(1000)
acc.withdraw(700)
acc.check_balance()

class home:
    def __init__(self):
        print(id(self))

s1=home()
print(id(s1))


