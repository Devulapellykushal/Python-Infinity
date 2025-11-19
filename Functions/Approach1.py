#define a function for adding two values
print("I'm before function definition")
def sumop(k,v):  #here k,v are formal parameters
    print("I'm inside of function definition")
    r=k+v  #r is local variable
print("I'm after function definition")
sumop(10,20)
print("*"*50)
sumop(100,200)