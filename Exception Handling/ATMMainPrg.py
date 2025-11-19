import sys
from ATMExcept import BalError,NegIpError

try:
    bal=int(input("Imagine your Account Balance:"))
except ValueError:
    print("The Value You Enter Must Be a Digit...")
    sys.exit()
s="""Choose and option
1.Send
2.Recieve
3.Check Bank Balance
4.Exit"""
print(s)
def Withdraw():
    global bal
    try:
        wamt=float(input("Enter Amount to to Send:"))
        if wamt>bal:
            raise BalError
        elif wamt<0:
            raise NegIpError
    except BalError:
        print("Insufficent Balance")
    except NegIpError:
        print("Don't enter Negative Amount")
    except ValueError:
        print("Don't Enter Str and Symbols")
    else:
        bal=(bal)-wamt
        print("A/C debited by {}".format(wamt))

        print("Your available Balance is {}".format(bal))
def Deposit():
    global bal
    try:
        damt=float(input("Enter Amount to Recieve:"))
    except ValueError:
        print("Don't enter values other than digits")
    else:
        bal=bal+damt
        print("A/C credited by {}".format(damt))
        print("Your Available Balance is {}".format(bal))

def BalanceCheck():
    print("Your account balance is {}".format(bal))
