import sys
while True:
    try:
        a=(input("Enter Values of a:"))
        b=(input("Enter Values of b:"))
        a=(float(a))
        b=(float(b))

    except ZeroDivisionError:
        print("Invalid Input -> Dont enter zero for denominator")
    except ValueError:
        print("Invalid Input -> Dont enter alnums,symbols,str")
    else:
        print(
            "-----Else Block-----"
        )
        c = a / b
        print(c, type(c))
        sys.exit()
    finally:
        print("-----Finally Block-----")
