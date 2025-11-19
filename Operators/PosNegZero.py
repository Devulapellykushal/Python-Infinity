# program for accepting a number and decide whether it is positive or negative or zero
n=float(input("Enter a number:"))
res="Zero" if(n==0) else "Positive" if(n>0) else "Negative"
print("{} is {}".format(n,res))