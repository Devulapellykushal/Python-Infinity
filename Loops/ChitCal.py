while True:
    print("-"*50)
    n=int(input("Enter the Chit Amount(20000,30000,50000):"))
    print("-"*50)
    if n<=0 or n not in [20000,30000,50000]:
        print("{} is Invalid Amount".format(n))
    else:
        break
print("The Tenure of Chit is 12 months")
print("-"*50)

s=int(input("Enter which Month Do you want to lift(It will be hilighted below):"))
if s<=0 or s>12:
    print("{} is Invalid Month".format(s))
else:
    print("Your Month is {}".format(s))
print("-" * 50)
amt=n-3000
i=1
while(i<13):
    amt = amt + 500
    if i == s:
        print("*" * 50)
        print("The Chit Amount to be lifted in {} month is {}".format(i, amt))
        print("*" * 50)
        print("(You need to pay 500 extra after lifting)")
        print("-"*50)
    else:
        print("The Chit Amount to be lifted in {} month is:".format(i))
        print(amt)
    i=i+1

print("-"*50)


# savings to the chitfunds
while True:
    print("-"*50)
    amt=int(input("Enter Amount(20000,30000,50000):"))
    print("-"*50)
    if n<=0 or n not in [20000,30000,50000]:
        print("{} is Invalid Amount".format(n))
    else:
        break
s=0
for i in range(1,13):
    s=0
    j=1
    v=2500
    while(j<13):
        if j<7:
            if s>0:
                u=v-s
                if u <1700:
                    print(1700-u)
                else:
                    print(u-1700)
            else:
                print("-"*50)
            u = v - 1700
            print("The {} month Savings are:{}".format(j,u))
            s+=u
            v=v-500
            j=j+1
        else:
            if s>0:
                u=v-s
                if u <1700:
                    print(1700-u)
                else:
                    print(u-1700)
            else:
                print("-"*50)
            u = v - 1700
            print("The {} month Savings are:{}".format(j,u))
            s+=u
            v=v+500
            j=j+1



        




