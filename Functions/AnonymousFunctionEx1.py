#define a function for calculating sum of 2 numbers
def sumop(a,b):
    return a+b
addop=lambda k,v:k+v #<class 'function'>


print(type(sumop))
res1=sumop(100,200)
print("Sum by using normal function",res1)
print(type(addop)) #<class 'function'>
res2=(addop(1000,2000))
print("Sum by using lambda function",res2)
# # varname=lambda params-list:Expression
# addop=lambda k,v:k+v