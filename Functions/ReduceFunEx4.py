#Program for Accepting list of Values and concat them by using reduce()
#ReduceFunEx4.py
import functools as ft
l=[word for word in input("Enter comma seperated values:").split("")]
res=ft.reduce(lambda i,j:i+""+j,l)
print(res)

