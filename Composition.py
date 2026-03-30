#============================== Composition =========================================================================

"""

Composition એ OOP concept છે જેમાં એક class માં બીજી class નો object હોય છે.
તે "has-a" relationship દર્શાવે છે.
એક object બીજા object પર depend હોય છે.
જો parent object delete થાય તો child object પણ delete થાય છે.
તે નાના component થી મોટું system બનાવવામાં મદદ કરે છે.
તે strong association છે.



"""
print("exmples of Composition ")
print("------------------------------------------------------")
print(" exmples number 1")
print("------------------------------------------------------")

class engine:
    def start(self):
        print("start engin")

class car:
    def __init__(self):
        self.engine=engine()

    def start(self):
        self.engine.start()

c=car()
c.start()


print("------------------------------------------------------")
print(" exmples number 2")
print("------------------------------------------------------")

class Teacher:
    def teach(self):
        print("Teching ...................")

class video:
    def play(self):
        print("tart vieo...................")

class Quiz:
    def start(self):
            print("quiz start ................")

class Course:
    def __init__(self,quiz):
        self.techer=Teacher()
        self.quize=Quiz
        self.video =video()


    def start_start(self):
        self.techer.teach()
        self.quize.start()
        self.video.play()

c=Course()
c.start_start()