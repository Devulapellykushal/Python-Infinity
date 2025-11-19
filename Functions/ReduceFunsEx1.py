#Program for Finding Sum of List of Values by using reduce()
#ReduceFunsEx1.py
import functools
l=[int(val) for val in input("Enter space seperated values:").split()]
res=functools.reduce(lambda i,j:i+j,l)
print(res)
