# while(1):
#     name=input("Enter A Name:")
#     if len(name)==0:
#         print("{} is Invalid Input".format(name))
#     else:
#         l=name.split()
#         for val in l:
#             if val==' ':
#                 continue
#             elif not val.isalpha():
#                 print("Invalid Name")
#             else:
#                 break

while(True):
    urname = input("Enter Ur Name:").strip()  # urname=Guido Van Ro4ssum
    if (len(urname) == 0):
        print("\tDon't enter space for Name--try again")
    else:
        words=urname.split()
        res="valid"
        for word in words:
            if not word.isalpha():
                res="Invalid"
                break
    if res=="Invalid":
        print("{} is Invalid Name ---> Please TryAgain".format(urname))
    else:
        print("{} is Valid Name".format(urname))
        break





