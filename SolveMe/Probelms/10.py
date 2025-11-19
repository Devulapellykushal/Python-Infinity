# 10. Write a Python program to find the list of words that are longer than n from a given list of words.
n=int(input("Enter n:"))
l=["kushal","kumar","red","redd","a","bb"]
res=[]
for val in l:
    if len(val)>n:
        res.append(val)
    else:
        continue
print(res)