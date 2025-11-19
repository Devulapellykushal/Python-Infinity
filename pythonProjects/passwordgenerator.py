# import numpy
import random
print("Password Generator")
chars="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*().,0123456789"
number=input("Enter No. Of Passwords:")
number=int(number)
length=int(input("Your Password Length:"))
print("Here are your passwords:")
for pwd in range(number):
    passwords=""
    for c in range(length):
        passwords+=random.choice(chars)
    print(passwords)

