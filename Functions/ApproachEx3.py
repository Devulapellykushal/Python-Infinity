#define a function for adding two values
#INPUT:Taken from function call Function body
#PROCESS:Done in Function Body
#RESULT:Displayed in function body
def sumop(k,v):
    r=k+v
    print("Sum({},{})={}".format(k,v,r))
#main program
k=int(input())
v=int(input())
sumop(k,v)