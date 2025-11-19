import sys
print("="*50)
print("\tARITHEMATIC OPERATIONS")
print("="*50)
print("\t1.Addition")
print("\t1.Substration")
print("\t1.Multiplications")
print("\t1.Division")
print("\t1.Mod Division")
print("\t1.Exponention")
print("="*50)
ch=int(input("Enter your choice :"))
print("="*50)
match ch:
    case 1:
        print("Enter two values for addition:")
        a,b=float(input()),float(input())
        print("sum({},{}={})".format(a,b,a+b))
    case 2:
        print("Enter two values for Sub:")
        a, b = float(input()), float(input())
        print("sub({},{}={})".format(a, b, a - b))
    case 3:
        print("Enter two values for Mul:")
        a, b = float(input()), float(input())
        print("mul({},{}={})".format(a, b, a * b))
    case 4:
        print("Enter two values for div:")
        a, b = float(input()), float(input())
        print("div({},{}={})".format(a, b, a / b))
    case 5:
        print("Enter two values for mod div:")
        a, b = float(input()), float(input())
        print("moddiv({},{}={})".format(a, b, a % b))
    case 6:
        print("Enter two values for pow:")
        a, b = float(input()), float(input())
        print("pow({},{}={})".format(a, b, a ** b))
    case 7:
        print("Thanks for using this program")
        sys.exit()
    case _:
        print("You have Entered Invalid Input")
print("="*50)





