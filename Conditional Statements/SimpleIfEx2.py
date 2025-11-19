#progrm for finding biggest of Three Numbers and check for equality

a=float(input("Enter a value"))
b=float(input("Enter a value"))
c=float(input("Enter a value"))
if a>b and a>c:
    print("Big({},{},{})={}".format(a,b,c,a))
if b>a and b>c:
    print("Big({},{},{})={}".format(a,b,c,b))
if c>a and c>b:
    print("Big({},{},{})={}".format(a,b,c,c))
if a==b and b==c and a==c:
    print("All numbers are equal")




