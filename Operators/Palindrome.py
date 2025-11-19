# Program for accepting and deciding a value whether it is palindrome
value=input("Enter a Value:")
res="Palindrome" if value==value[::-1] else "Not Palindrome"
print("{} is {}".format(value,res))

# value=input("Enter a Value:").lower()
# res="Palindrome" if value==value[::-1] else "Not Palindrome"
# print("{} is {}".format(value,res))
#
# value=input("Enter a Value:").upper()
# res="Palindrome" if value==value[::-1] else "Not Palindrome"
# print("{} is {}".format(value,res))