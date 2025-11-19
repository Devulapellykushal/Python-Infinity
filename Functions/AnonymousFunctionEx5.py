#finding sum and avg of list by using anonymous functions
def sum(lst):
    s=0
    for i in lst:
        s=s+i
    return s
def avg(lst):
    return sum(lst)/len(lst)

sumof=lambda lst:sum(lst)
avgof=lambda lst:avg(lst)

lst=[int(val) for val in input("Enter Space seperated Values: ").split()]
sumoff=sumof(lst)
avgoff=avgof(lst)
print("Sum of {} is {}".format(lst,sumoff))
print("Avg of {} is {}".format(lst,avgoff))










