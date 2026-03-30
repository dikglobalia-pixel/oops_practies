#==================================== Ride Booking System =========================================

"""
in this used enter distnaces 

3 type of ride
1.miniride
3.primeride

payment method

booking ride

"""

class Ride:
    def __init__(self,distance):
        self.distance = distance

    def calculate_fare(self):
        pass

class miniride(Ride):
    def calculate_fare(self):

        return self.distance * 20
    
class Primeride(Ride):
    def calculate_fare(self):
        return self.distance * 87
    
class Payment:
    def pay (self,amount):
        pass

class Gpay(Payment):
    def pay(self,amount):
        amount += 0.20
        print(f"paid amount{amount} google pay")

class CashPayment(Payment):
    def pay(self, amount):
        print(f"paid amount{amount} cash payment")


class Booking:

    def __init__(self,payment,ride):
        self.ride=ride
        self.payment=payment

    def conform(self):
        fare=self.ride.calculate_fare()
        print("Ride book rafe",fare)
        self.payment.pay(fare)


c=miniride(30)
p=Gpay()
b=Booking(p,c)
b.conform()



del b
print(c.calculate_fare())
