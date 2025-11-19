#progrm for finding biggest of Three Numbers and check for equality

a=float(input("Enter a value:"))
b=float(input("Enter a value:"))
c=float(input("Enter a value:"))
if (b<a>c):
    print("Big({},{},{})={}".format(a,b,c,a))
if (a<b>c):
    print("Big({},{},{})={}".format(a,b,c,b))
if (a<c>b):
    print("Big({},{},{})={}".format(a,b,c,c))
if(a==b==c):
    print("All Values are equal")
