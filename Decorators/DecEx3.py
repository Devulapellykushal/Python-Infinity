

def square(gv):
    def calculate():
        n=gv()
        res=n**2
        return n,res
    return calculate
def squareroot(calc):
    def operation():
        n,sqv=calc()
        sqrtval=n**0.5
        return n,sqv,sqrtval
    return operation
def cbroot(op):
    def abc():
        n,sqv,sqrtval=op()
        cb=n**(1/3)
        return n,sqv,sqrtval,cb
    return abc
@cbroot
@squareroot
@square
def getval():
    return float(input("Enter values:"))

n,sqv,sqrtv,abc=getval()
print(n,sqv,sqrtv,abc)