# write a py program for finding biggest of three numbers using anonymous function

def bigg(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    elif c>a and c>b:
        return c
biggest=lambda j,k,q:bigg(j,k,q)
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
c=int(input("Enter value of c:"))
res=biggest(a,b,c)
print("Biggest({},{},{})={}".format(a,b,c,res))
