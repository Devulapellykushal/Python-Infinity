# NameValid.py
from Names import NotNameError,EmptyName
def notname(name:str):
    if name.isalpha():
        return name
    elif len(name)==0:
        raise EmptyName
    else:
        raise NotNameError
