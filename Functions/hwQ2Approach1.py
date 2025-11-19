# return and take input in functioncall
def sqarea(a):
    area=a*a
    return area
side=float(input("Enter the size of a side of Square:"))
res=sqarea(side)
print("Area of Square is {}".format(res))
