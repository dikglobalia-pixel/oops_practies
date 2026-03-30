#================================ What is Types of Polymorphism =========================

#=== Polymorphism ===

"""

                         type of a Polymorphism
                                 /      \
                                /        \
                               /          \
        Compile-Time Polymorphism          Run-Time Polymorphism
           /              \
          /                \                           
         /                  \
Method Overloading        Operator Overloading







"""

#====================================== Compile-Time Polymorphism =====================================

"""
Compile-Time Polymorphism એ polymorphism નો પ્રકાર છે જેમાં method compile time પર resolve થાય છે.
એનો અર્થ કે function call program run થાય તે પહેલાં નક્કી થાય છે.
તે method overloading અને operator overloading દ્વારા થાય છે.
આમાં behavior પહેલાથી fix હોય છે.
તે performance સુધારે છે કારણ કે runtime પર decision લેવું પડતું નથી.
Python માં આ partial support છે.


Compile-time polymorphism માં function પહેલાથી નક્કી થાય છે, runtime પર બદલાતું નથી.

Compile-Time Polymorphism નો ઉપયોગ ત્યારે કરો જ્યારે behavior પહેલાથી fix હોય.
એનો અર્થ કે function શું કરશે તે પહેલાથી નક્કી હોય છે.

Example: Calculator

+ હંમેશા addition કરે છે
runtime પર નિર્ણય લેવાની જરૂર નથી

ઉપયોગ કરો જ્યારે:

flexibility જરૂરી ન હોય
dynamic decision ન જોઈએ
fast execution જોઈએ

👉 કારણ કે system ને runtime પર વિચારવું નથી પડતું, તેથી speed વધે છે.

🇬🇺 Gujarati Deep Explanation

જો તમને પહેલાથી ખબર છે કે function શું કરશે, તો Compile-time polymorphism ઉપયોગ કરો.
આમાં system simple હોય છે અને runtime પર કોઈ decision લેવાનું નથી.
આથી execution fast બને છે.




"""

import numbers
from pyclbr import Class


print(10+20)

print("exmples 1")

class Number:
        def __init__(self, number):
                self.number=number
        def sum(self,values):
                return self.number + values

n=Number(10)
print(n.sum(20))