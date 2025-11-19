#Program finding Biggest of Two Number and check for equality by using if..else stmt
a=float(input("Enter a value:"))
b=float(input("Enter a value:"))
if a>b:
    print("Big({},{})={}".format(a,b,a))
else:
    if b>a:
        print("Big({},{})={}".format(a, b, b))
    else:
        print("Both values are equal")
