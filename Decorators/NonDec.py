
def val():
    return 5
def square():
    n=val()
    print("square of {} is {}".format(n,n**2))
def sqrt():
    n=val()
    print("sqrt of {} is {}".format(n,n**(1/2)))
square()
sqrt()