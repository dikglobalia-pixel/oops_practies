"""
==========================================Variable Scope=====================================================
3 type of scope
1.local
2.gobal
3.nonlocal

"""
"""
========================================== Variable Scope =======================================

Variable scope એટલે variable ક્યાં access થઈ શકે તે.
તે variable ની visibility અને lifetime define કરે છે.
Python માં ત્રણ scope છે: Local, Global, Nonlocal.
દરેક scope access control કરે છે.
Scope સમજવાથી error ટાળવામાં મદદ મળે છે.
તે code ને organized રાખે છે.

"""

#===================================Local Scope=====================================

"""
Local variable function અંદર define થાય છે.
તે function અંદર જ use થાય છે.
Function પૂરો થાય પછી variable delete થાય છે.
તે conflict અટકાવે છે.

** why used local veriable 

1️⃣ Data Safety

Function બહારથી variable access ના થાય → data secure રહે

2️⃣ No Conflict

Same variable name અલગ function માં use કરી શકાય

2. Function Logic માટે

👉 calculation, processing

✔️ 3. Security માટે

👉 sensitive data બહાર expose ન કરવું હોય

✔️ 4. Independent Function બનાવવા

👉 દરેક function પોતાનું data manage કરે

"""
print("-----------------------------------------------(local scope )-----------------------------------------------")
def test():
    x=10
    print(x)
test()

#============================================================= Global Scope =----------------------------=================

"""
Global variable function બહાર define થાય છે.
તે બધે access થઈ શકે છે.
Modify કરવા global keyword વાપરવું પડે છે.
તે shared data માટે ઉપયોગી છે.



"""
x=10
def hp():
    x=55
    print(x)
hp()
print(x)

print("--------change gloibal vales inside in funcation ------------------------------")

x=10
def hp():
    global x
    x=55
    print(x)
hp()
print(x)

#======================================= Nonlocal Scope ==================================================

"""
Nonlocal variables nested function માં હોય છે.
તે outer function ના variable ને refer કરે છે.
તે માટે nonlocal keyword વાપરે છે.
તે local પણ નથી અને global પણ નથી.
તે advanced cases માં ઉપયોગી છે.

"""

def outer():
    x=500
    print(x)

    def inner():
        nonlocal x
        x=10
        print(x)

    inner()
    print(x)
outer()