#=>Accept the List Salary Values within the Range of 0 to 1000 (Neg Values and More than 1000 not allowed)
#=>Obtain List of Salaries ranges from 0 to 500
#=>Obtain List of Salaries ranges from 501 to 1000
#=>Give 10% Hike those employes whose Sal ranges from 0 to 500
#=>Give 20% Hike those employes whose Sal ranges from 501 to 1000
#=>Find the Total Salary of employees whose salary ranges from 0 to 500 before and after hike
#=>Find the Total Salary of employees whose salary ranges from 501 to1000 before and after hike
#FilterMapReduceEx.py
import functools
def bhai():
    print("Enter List of Salaries ranges from 0 to 1000:")
    oldsals = [float(sal) for sal in input().split() if 0 <= float(sal) <= 1000]
    print("Given Salaries")
    print(oldsals)
    sal_0_500=list(filter(lambda i,j:))

bhai()