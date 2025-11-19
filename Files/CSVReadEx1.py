# program for reading data from csv file by using csv module
# use of reader class used for reading values in csv file in form of table
import csv
with open("//Users//devulapellykushalkumarreddy//Downloads//student.csv") as fp:
    csvr = csv.reader(fp)
    print(type(csvr))  #factory function   here csvr is an obj of <class,_csv.reader>
    for r in csvr:
            print(r)


