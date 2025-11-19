#Division.py<-----File Name and Module Name

from Hyd import DivisionByZeroError
def divop(a,b):
    if b==0:
        raise DivisionByZeroError
    else:
        return a/b


