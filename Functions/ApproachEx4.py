#define a function for adding two values
#INPUT:Taken from function call Function body
#PROCESS:Done in Function Body
#RESULT:Function call  single line and multiline

def sumop():
    #Take Input
    k = int(input())
    v = int(input())
    #Process Result
    c=k+v
    #Give Result to Function call
    return k,v,c   #here return statement not only returns one value but also returns more than one value

# Main program

a,b,l=sumop()  #Function call
print("sum({},{})={}".format(a,b,l))

res=sumop()
print(res,type(res))
