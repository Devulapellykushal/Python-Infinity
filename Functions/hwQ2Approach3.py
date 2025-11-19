# return and no input
def sqarea():
    side = float(input("Enter the size of a side of Square:"))
    area = side * side
    return area
res=sqarea()
print("Area of square is {}".format(res))