# program for creating csv files using py lang
import csv #step-1
hname=["EmpNo,Name,Sal"] #step-2
records=[[100,"Rossum",5.3],
         [300,"Dennis",4.5],
         [400,"Rennis",4.345],
         [500,"Bennis",5.5],
         [600,"Tennis",3.5]]
#choose the CSV file name and open it into write mode
with open("//Users//devulapellykushalkumarreddy//PycharmProjects//CSV//empp.csv","w") as fp:
    csvwr=csv.writer(fp)
    #write the header names
    csvwr.writerow(hname)
    #write Records
    csvwr.writerows(records)
    print("Csv file created dynamically using python ")


