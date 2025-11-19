while True:
    n = int(input("Enter the Chit Amount(20000,30000,50000):"))
    if n <= 0:
        print("{} is Invalid Amount".format(n))
    print("The Tenure of Chit is 12 months")
    s = int(input("Enter which Month Do you want to lift:"))
    if s <= 0:
        print("{} is Invalid Month".format(s))

    match s:
        case 1:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n - 2500))

        case 2:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n - 2000))

        case 3:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n - 1500))

        case 4:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n - 1000))
        case 5:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n - 500))
        case 6:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n))

        case 8:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n + 500))

        case 9:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n + 1000))
        case 10:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n + 1500))

        case 11:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n + 2000))

        case 12:
            print("Your Input month is {}".format(s))
            print("Chit amount to lift is {}".format(n + 2500))

        case _:
            print("The Entered Input is Wrong Month")