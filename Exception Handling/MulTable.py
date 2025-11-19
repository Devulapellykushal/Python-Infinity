# MulTable.py<---FileName And Module Name
from MulExecpt import NegNumError,ZeroError
def yes(a):
    if a<0:
        raise NegNumError
    elif a==0:
        raise ZeroError
    else:
        for i in range(1,11):
            print("{}x{}={}".format(a,i,a*i))
