# ============================ Food Delivery System ===================================================================
"""
in this i am added one feture

---------- added dilivery  and fees

"""
class User:
    def __init__(self,name):
        self.name=name
        self.orders=[]

class Restaurant:
    def __init__(self,name):
        self.name=name
        self.menu=[]

    def add_item(self,food):
        self.menu.append(food)

class Food:
    def __init__(self,name,price):
        self.name=name
        self.price=price

class Delivery:
    def pickup(self):
        return 0
    def bike(self):
        return 30
    def truck(self):
        return 80
    
class Payment:
    def pay(self,amount):
        pass

class Cashpayment(Payment):
    def pay(self, amount):
        print("paid",amount,"via Card")

class CardPayment(Payment):
    def pay(self, amount):
        print("Paid",amount,"via Card")

class Order:
    def __init__(self,user,restaurant,payment,delivery):
        self.user=user
        self.restaurant=restaurant
        self.payment=payment
        self.items=[]
        self.delivery_fees=delivery

    def add_item(self,food):
        self.items.append(food)

    def total(self):
        return sum(item.price for item in self.items)

    def place_order(self):
        total_amount=self.total()
        total_amount += self.delivery_fees
        print(f"{self.user.name} prder from {self.restaurant.name}")

        for item in self.items:
            print("-",item.name,item.price)

        print("Total",total_amount)
        print("other fees",self.delivery_fees)
        self.payment.pay(total_amount)

u=User("jay")
f=Food("pizza",220)
f1=Food("coco",2001)
r=Restaurant("desi thaba")
r.add_item(f)
r.add_item(f1)
payment=Cashpayment()
d=Delivery()
m=d.truck()
o=Order(u,r,payment,m)

o.add_item(f)
o.place_order()