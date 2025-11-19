# program for reading values from keywords until user clicks @
l=[]
while(True):
    val=input("Enter Value(Press @ to Stop):")
    if(val=="@"):
        break
    else:
        l.append(val)
# else:      do not execute because loop terminates
#     print(l)
print(l)