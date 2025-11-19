#not return value  not take input in function call

def rectarea():
    l=float(input("Enter Length of Rectangle:"))
    b=float(input("Enter Breadth fo Rectangle:"))
    a=l*b
    print("Area of Rectangle with length {} and breadth {} is {}".format(l,b,a))
rectarea()