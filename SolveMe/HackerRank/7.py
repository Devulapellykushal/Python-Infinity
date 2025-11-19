# Introduction
# importing the module
import calendar
# function
def is_leap(year):
    leap = False
    if calendar.isleap(year):
        leap = True
    return leap
year=int(input())
s=is_leap(year)
print(s)
