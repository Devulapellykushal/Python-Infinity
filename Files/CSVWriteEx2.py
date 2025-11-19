# program for adding record to existing csv file
import csv
record=[700,"kushal",344]
with open("/Users/devulapellykushalkumarreddy/PycharmProjects/CSV/empp.csv","a") as fp:
    csvwr=csv.writer(fp)   #here cswr is an obj of <class,csv.writer)
    csvwr.writerow(record)
    print("Record added Successfully")