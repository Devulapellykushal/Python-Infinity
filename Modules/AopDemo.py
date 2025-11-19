from AopMenu import AopMenu
from Operations import *
import sys
while(True):
    AopMenu()
    ch=int(input("Enter your Choice:"))
    match(ch):
        case 1:
            addop()
        case 2:
            subop()
        case 3:
            mulop()
        case 4:
            divop()
        case 5:
            modop()
        case 6:
            expop()
        case 7:
            sys.exit()
        case _:
            print("UR Selection of Operation wrong-try again")
