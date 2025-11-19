# 9. Write a Python program to clone or copy a list.
l=[1,2,3,4,5]
l1=l.copy()
print("l =",l,type(l),id(l))
print("l1 =",l1,type(l1),id(l1))  #shallow copy

l2=l
print("l2 =",l1,type(l2),id(l2))  #deep copy
