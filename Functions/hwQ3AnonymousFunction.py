# program which will accept no of days and convert it into no of years ,months,left out days using anonymous function
def cal(s):
    if s>=365:
        year=s//365
        day = s % 365
        month = day // 30

        if day >= 30:
            dayyy=day%30
            print("{} days = {} years {} months {} days".format(s,year,month,dayyy))
        else:
            dayyy = day % 30
            print("{} days = {} years {} months {} days".format(s,year,month,dayyy))
    else:
        year=s//365
        month=s//30
        day=s%30
        print("{} days = {} years {} months {} days".format(s,year,month,day))

calculation=lambda s:cal(s)

#main function
days=int(input("Enter no.of days:"))
if days<0:
    print("{} is Invalid No of days".format(days))
else:
    res=calculation(days)


