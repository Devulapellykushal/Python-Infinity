#Program for Finding Sum of Two List Objects
print("Enter the Numerical For First List:")
lst1=[float(val) for val in input().split()]
print("Enter the Numerical For Second List:")
lst2=[float(val) for val in input().split()]
l3=list(map(lambda x,y:x+y,lst1,lst2))
for i,j,k in zip(lst1,lst2,l3):
    print("{}--> {} --->{}".format(i,j,k))