# program for finding sum of digits of given number
num=int(input("Enter a number for finding digits sum:"))
if num<=0:
    print("{} is invalid Input".format(num))
else:
    s=0
    while(num>0):
        digit=num%10
        s=s+digit
        num=num//10
    else:
        print("Sum of digits is",s)

