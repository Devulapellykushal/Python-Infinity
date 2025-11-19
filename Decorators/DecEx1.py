# program for demonstrating decorator
#DecEx1.py
def getval():
    return 3
def square(a): #decorator
    print("Decorator called")
    def calculate():  #inner function  --->actual work will be done
        n=a()
        res=n**2
        return res
    # return res --->error
    return calculate
kvr=square(getval)
print(kvr,type(kvr()))
res=kvr()
print(res)