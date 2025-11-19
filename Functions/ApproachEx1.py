#define a function for adding two values
#INPUT:Taken from function call
#PROCESS:Done in Function Body
#RESULT:Function Call
def sumop(a,b):  #here k,v are formal parameters
    print("I'm inside of function definition")
    c=a+b  #r is local variable
    return c
print(type(sumop))
k=int(input())
v=int(input())
res=sumop(k,v)
print(res)#function call