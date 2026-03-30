a=10
print(id(a))
b=a
print(id(b))
a=20
# c=0
# print(c)
print("we can print a vaolues",a)
print("print b values ",b)
# dirrect between "=" and copy

l=[1,2,3]
print(id(l))

k=l
print(id(k))
print("i am used copy()")

m=[1,2,3,0]

print(id(m))
o=m.copy()
print(id(o))
m.append(30)
print("we can print m vaolues",m)
print("print o values ",o)
#==================
v=[1,2,3,0]

p=v

p.append(40)
print(id(p))
print(id(v))
print(p)
print(v)

print("===[]====")
a=[1,2,3]
b=a
a += [4,5]

print(b)



a=[1,2,3]
b=a
a = a+[4]

print(b)
