#Program for Finding Sum of List of Values by using reduce()
#ReduceFunsEx2.py
import functools
def sol(a,b):
    return a+b

print("Enter space seperated values:")
l=[int(val) for val in input().split()]
res=functools.reduce(sol,l)
print(res)