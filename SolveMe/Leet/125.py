# # Input: s = "A man, a plan, a canal: Panama"
# # Output: true
# # Explanation: "amanaplanacanalpanama" is a palindrome.
s = "A man, a plan, a canal: Panaa"
# l=list(s.lower())
# print(s)
# for i in l:
#     if i.isalpha()==False:
#         l.remove(i)
# # print(l)
# for i in l:
#     if i.isalpha()==False:
#         l.remove(i)
# print(l)
# if l==l[::-1]:
#     print("Is Palindrome")
# else:
#     print("Not a palindrome")
# l=[i for i in s.lower() if i.isalpha()]
# print(l)
# s = "A man, a plan, a canal: Panama"
# l = list(filter(str.isalpha, s.lower()))
# print(l)  # ['a', 'm', 'a', 'n', 'a', 'p', 'l', 'a', 'n', 'a', 'c', 'a', 'n', 'a', 'l', 'p', 'a', 'n', 'a', 'm', 'a']
# l=list(filter(str.isalpha,s.lower()))
# print(l)
l=list(filter(str.isalpha,s.lower()))
print(l)
i=0
j=len(l)-1
while i<j:
    if l[i]!=l[j]:
        print("Not a palindrome")
        break
    else:
        print("Is a palindrome")

    i+=1
    j-=1