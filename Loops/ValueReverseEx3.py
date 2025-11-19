# program for obtaining reverse of a given value without using extended slicing for int
val=int(input("Enter Value:"))
if val<=0:
    print("Invalid Input")
else:
    rv=0
    on=val
    while(val>0):
        dig=val%10
        rv=rv*10+dig
        val=val//10
    else:
        print("REVERSED NUMBER:",rv)
        if rv==on:
            print("Is Palindrome",on)
        else:
            print("Is not Palindrome",on)



