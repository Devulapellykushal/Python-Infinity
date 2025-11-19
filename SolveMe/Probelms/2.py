# 2. Write a Python program to multiply all the items in a list.
l=[1,2,3,"s",5]
m=1
for val in l:
    if type(val)==int or type(val)==float:
        m=m*val
    else:
        print("The list contains alphabets or alnum or special characters")
        break
else:
    print("list = {}".format(l))
