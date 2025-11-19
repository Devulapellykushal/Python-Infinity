# program to find biggest of two numbers and check for equality
a=float(input("Enter First value:"))
b=float(input("Enter Second value:"))
if a>b:
    print("Big({},{})={}".format(a,b,a))
if b>a:
    print("Big({},{})={}".format(a,b,b))
if a==b:
    print("Both are Equal")



