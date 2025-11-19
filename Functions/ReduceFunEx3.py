#Program for Accepting List of Numerical value and get Max Value by using Reduce Function
#ReduceFunEx3.py
import functools as ft
print("ENTER SPACE SEPERATED VALUES:")
l=[int(val) for val in input().split()]
maximum=ft.reduce(lambda i,j:i if i>j else j,l)
print("Max({})={}".format(l,maximum))
minimum=ft.reduce(lambda i,j:i if i<j else j,l)
print("Min({})={}".format(l,minimum))