d=int(input("Enter a value:"))
if d==0:
    print("{} is zero".format(d))
else:
    if d==1:
        print("{} is one".format(d))
    else:
        if d==2:
            print("{} is Two".format(d))
        else:
            if d == 3:
                print("{} is Three".format(d))
            else:
                if d == 4:
                    print("{} is Four".format(d))
                else:
                    if d == 5:
                        print("{} is Five".format(d))
                    else:
                        if d == 6:
                            print("{} is SIX".format(d))
                        else:
                            if d == 7:
                                print("{} is seven".format(d))
                            else:
                                if d == 8:
                                    print("{} is eight".format(d))
                                else:
                                    if d == 9:
                                        print("{} is nine".format(d))
                                    else:
                                        if d<0 and d not in [-1,-2,-3,-4,-5,-6,-7,-8,-9]:
                                            print("{} is a negative number".format(d))
                                        else:
                                            if d in [-1,-2,-3,-4,-5,-6,-7,-8,-9]:
                                                print("{} is negative digit".format(d))
