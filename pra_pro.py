class User:
    def __init__(self,password):
        self.__password=password

    def set_password(self,values):
        self.__password=values

        return "password is change",self.__password
    
    def showpassword(self):
        return self.__password
    
c=User(25252)
print(c.showpassword())
print(c.set_password(123745))
print(c.showpassword())