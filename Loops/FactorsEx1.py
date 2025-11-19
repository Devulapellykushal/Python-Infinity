# program for obtaining factors of a given number
num=int(input("Enter a Number for finding its factors:"))
if num<=0:
   print("Invalid Input".format(num))
else:
    for i in range(1,(num//2)+1):
        if num%i==0:
            print(i)
    print(num)