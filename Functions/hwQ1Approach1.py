#return value and take value in functioncall

def rectarea(k,v):
    a=k*v
    return a

k=float(input("Enter length of Rectangle:"))
v=float(input("Enter Breadth of Rectangle:"))
s=rectarea(k,v)
print("Area of Rectangle with length {} and breadth {} is {}".format(k,v,s))
