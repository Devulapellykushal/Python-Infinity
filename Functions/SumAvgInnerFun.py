# program to find sum and avg of list using functions

def readvalues():
    nov=int(input("How many values sum and average you want to find:"))
    if nov<=0:
        # return (list())
        return []  #returning empty list
    else:
        l=[]  #create and empty list for appending values
        for v in range(1,nov+1):
            value=float(input("Enter  {} value:".format(v)))
            l.append(v)
        return l
def findsumavg():   #lstobj=[10,20,30,40,50]    #lstobj is formal parameters
    lstobj=readvalues()
    if len(lstobj)==0:
        return []
    else:
        s=0
        for val in lstobj:
            s=s+val
        else:
            print("sum={}".format(s))
            print("Avg={}".format(s/len(lstobj)))

#main function
findsumavg()