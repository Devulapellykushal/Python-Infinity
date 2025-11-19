# return and not taking input
def rectarea():
    l = float(input("Enter the length of rectangle:"))
    b = float(input("Enter the breadth of rectangle:"))
    a=l*b
    return a
res = rectarea()
print("Area of rectangle is {}".format(res))
