# write a py program to seperate positive and negative numbers from a given list
def positive(val):
    return True if val>0 else False

def negative(val):
    return False if val>0 else True

lst=[10,20,30,40,0,-3,-5,-45]
filterobj1=filter(positive,lst)
filterobj2=filter(negative,lst)
p=list(filterobj1)
n=list(filterobj2)
print(p)
print(n)