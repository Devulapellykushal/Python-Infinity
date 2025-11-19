def palin(k):
    for i in k:
        for j in k[::-1]:
                if i==j:
                    continue
                else:
                    break
    return "is palin"

a=input("Enter a word or numerical value to check whether it is a palindrome or not:")
res=palin(a)
print(res)
