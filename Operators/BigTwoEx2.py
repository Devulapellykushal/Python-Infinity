# program to find big of two numbers using nested ternary
a=float(input("Enter value of a:"))
b=float(input("Enter value of b:"))
#logic
res=a if a>b else b if b>a else "Both are equal"
print("Big({},{})={}".format(a,b,res))
