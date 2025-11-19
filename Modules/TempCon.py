from TempConChart import bcc
from bccfunctions import *
import sys
bcc()
while(True):
    ch=int(input("Enter your Choice:"))
    match(ch):
        case 1:
            d2b()
            sys.exit()
        case 2:
            d2o()
            sys.exit()
        case 3:
            d2h()
            sys.exit()
        case 4:
            b2d()
            sys.exit()
        case 5:
            b2o()
            sys.exit()
        case 6:
            b2h()
            sys.exit()
        case 7:
            o2d()
            sys.exit()
        case 8:
            o2b()
            sys.exit()
        case 9:
            o2h()
            sys.exit()
        case 10:
            h2d()
            sys.exit()
        case 11:
            h2b()
            sys.exit()
        case 12:
            h2o()
            sys.exit()
        case _:
            print("Enter Correct input")

