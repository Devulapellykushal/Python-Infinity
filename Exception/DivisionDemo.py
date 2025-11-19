# DivisionDemo.py  <----File Name and Module Name
from Division import divop
from Hyd import DivisionByZeroError
try:
    a=int(input("Enter Value of a:"))
    b=int(input("Enter Value of b:"))
    res = divop(a, b)
except DivisionByZeroError:
    print("Donot enter Zero for denominator value")
except ValueError:
    print("Dont enter alnums,alpha,strings,symbols")
else:
  print(res)
finally:
    print("Finally Block Executed")