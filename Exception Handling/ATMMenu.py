from ATMMainPrg import Deposit,BalanceCheck,Withdraw
import sys
def atmip():
    try:
        ch = int(input("Enter your Option:"))
    except ValueError:
        print("ch value must be an integer between 1-4.")
    else:
        match(ch):
            case 1:
                print("-"*50)
                Withdraw()
                print("-"*50)

            case 2:
                print("-"*50)
                Deposit()
                print("-"*50)

            case 3:
                print("-"*50)

                BalanceCheck()
                print("-"*50)

            case 4:
                print("-"*50)

                print("Thank You! For Visiting--->Visit Again")
                print("-"*50)
                sys.exit()

            case _:
                print("-"*50)

                print("Check Input it is Wrong")
                print("-" * 50)


while True:
        r=atmip()