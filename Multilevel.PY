"""

Multilevel inheritance એ inheritance નો type છે જેમાં એક class બીજી class પાસેથી inherit કરે છે અને પછી ત્રીજી class બીજી પાસેથી inherit કરે છે.
તે grandparent → parent → child જેવી chain બનાવે છે.
Child class તેના parent અને ancestor ના બધા methods access કરી શકે છે.
તે step-by-step functionality વધારવા માટે ઉપયોગી છે.
તે structured અને layered system બનાવવા માટે ઉપયોગી છે.


Production માં multilevel inheritance hierarchy બનાવવા માટે use થાય છે.
તે system ને layers માં divide કરે છે.
દરેક layer નવી functionality આપે છે.
તે reuse વધારે છે.
તે modular design આપે છે.
તે large projects માં use થાય છે.


"""

class Animal:
    def eat(self):
        print("eating ...")

class Dog(Animal):
    def brank(self):
        print("branking")

class Puppy(Dog):
    def play(self):
        print("playing")

p=Puppy()
p.eat()
p.brank()
p.play()        