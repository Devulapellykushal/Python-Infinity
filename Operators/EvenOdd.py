# program for deciding whether the given number is even or odd
n=float(input("Enter a number:"))
res="Even Number" if n%2==0 else "Odd Number"
print("{} is {}".format(n,res))