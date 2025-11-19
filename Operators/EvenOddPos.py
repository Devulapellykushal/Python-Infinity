# program for accepting a number and decide whether it is positive or negative or zero only for positive number
# if user enters negative number ----->display Invalid Input
n=float(input("Enter value of n:"))
res="Invalid Input" if (n<0) else "Even" if n%2==0 else "Odd"
print("{} is {}".format(n,res))