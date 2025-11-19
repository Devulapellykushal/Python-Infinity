#Program for Obtaining Squares and Square Roots for List of Values
l=[float(val) for val in input("Enter space seperated values:").split()]
l1=list(map(lambda val:val**2,l))
l2=list(map(lambda val:val**0.5,l))
print("Actual numbers\t\tSquares\t\tSquareRoots")
for i,j,k in zip(l,l1,l2):
    print("{}\t\t{}\t\t{}".format(i,j,k))