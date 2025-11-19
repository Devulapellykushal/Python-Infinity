# program to find biggest of two numbers using ternary operator
a=float(input("Enter value of a:"))
b=float(input("Enter value of b:"))
# logic
Bigv=a if a>b else b
print("Big({},{}) = {}".format(a,b,Bigv))
# for both values same this doesnot work