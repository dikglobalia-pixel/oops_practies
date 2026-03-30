# ============================== Online Learning Platform ============================================\

"""
course: price name

user name ehich couse added 

payments -paypal,gpay

enrollmet
user,payments

checkout 
-total,paymenst

"""
class Course:
    def __init__(self,price,title):
        self.price = price
        self.title = title

class User:

    def __init__(self,name):
        self.name =name
        self.course=[]

    def enroll(self,course):
        self.course.append(course)

        print(f"{self.name} is enroll in {course.title}")

class Payment:

    def pay(self,amount):
        pass

class Gpay(Payment):

    def pay(self, amount):
        print(f"paid {amount} using gpay")

class Paypal(Payment):
    def pay(self, amount):
        print(f"paid{amount}using paypal")



class Enrollment:
    def __init__(self,user,payment):
        self.user=user
        self.payment=payment

    def checkout(self):
        total=sum(course.price for course in self.user.course)

        print("total amount",total)

        self.payment.pay(total)

c=Course(200000,"python basic")
c1=Course(5000,"fastapi")
u=User("rajesh")
u.enroll(c1)
u.enroll(c)
p=Gpay()
e=Enrollment(u,p)
e.checkout()

    