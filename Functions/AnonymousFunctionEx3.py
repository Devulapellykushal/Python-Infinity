# program to find max and min from list of numbers

maxof=lambda l:"All are equal" if len(set(l))==1 else max(l)
minof=lambda l:"All are equal" if len(set(l))==1 else min(l)


#mainprogram
print("list of values seperated by space:")
l=[int(val) for val in input().split()]
print(l)
print("Max of l:",maxof(l))
print("Min of l:",minof(l))
# print(max(l),min(l))