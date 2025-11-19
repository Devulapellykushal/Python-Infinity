# write a py prog that will read emp details from keyboard such as
# empno,emp name,salary,designation
# write a python program which will read employee records from file(emp.data) where it contains employee records

import pickle
with open("new.data","ab") as n:
    print("-"*50)
    empno=int(input("Enter Emp no:"))
    empname=(input("Enter Emp name:"))
    sal=float(input("Enter Employee Sal:"))
    dsg=input("Enter employee designation:")
    print("-"*50)
# create empty list            
    l=[]
    l.append(empno)
    l.append(empname)
    l.append(sal)
    l.append(dsg)
    # save or transfer data to file
    pickle.dump(l,n)
    print("Employee Record Saved in File Successfully..")