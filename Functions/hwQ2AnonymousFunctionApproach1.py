# write a py program which will accept a word or numerical value and check whether it is a palindrome or not using anonymous function

def palin(k):
    if k==k[::-1]:
        return True
    else:
        return False

a=input("Enter a word or numerical value to check whether it is a palindrome or not:")
res=palin(a)
print(res)




