from MulTable import yes
from MulExecpt import ZeroError,NegNumError
try:
    ip=int(input("Enter a number for Table:"))
    b = yes(ip)
except ZeroError:
    print("Donot enter 0 as input")
except NegNumError:
    print("Donot enter neg numbers")
except ValueError:
    print("donot enter str or symbols")

