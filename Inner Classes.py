class Outerclass:
    def __init__(self):
        self.name = "Outer class"

    class InnerClass:
        def __init__(self):
            self.name="Inner class"

        def display(self):
            print(self.name)


outer=Outerclass()
print("-----------------------------------------")
inner = outer.InnerClass()
inner.display()


# ============ Outer Class Accessing Inner Class Method

class Outerclass:
    def __init__(self):
        self.name = "Outer class"

    class InnerClass:
        def __init__(self):
            self.name ="Onner class"

        def display(self):
            print(self.name)
    
    def outer_method(self):
        print("Outer method is called")

        inner_instance = self.InnerClass()
        inner_instance.display()

outer=Outerclass()
outer.outer_method()

print("Accessing Outer Class Variables in Inner Class")
print("------------------------------------------------------")
print("------------------ exmples number 2 ------------------")
print("---------------------------------- -------------------")

class OuterClass:
    def __init__(self,name):
        self.name = name

    class Innerclass:
        def __init__(self,outer_instance):
            self.outer_instance =outer_instance

        def access_outer_variable(self):
            print("Outer class variable",self.outer_instance.name)

outer = OuterClass("Outerclass Name")

inner=outer.Innerclass(outer)
inner.access_outer_variable()