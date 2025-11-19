# NameValidationDemo.py<---File Name and Module Name
from NameValid import notname
from Names import NotNameError,EmptyName
try:
    name=input("Enter a String Name:")
    res=notname(name)
except NotNameError:
    print("Enter only pure alphabet values,Donot Enter numbers and Special Symbols")
except EmptyName:
    print("Enter Something,The String is Empty Boss")
else:
    print(res)
finally:
    print("Finally Block Executed for sure")