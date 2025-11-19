# program for reading data from csv file by using csv module by using DictReader()
# use of reader class used for reading values in csv file in form of list
import csv
with open("//Users//devulapellykushalkumarreddy//Downloads//student.csv") as fp:
    csvdr = csv.DictReader(fp)
    print(type(csvdr))  #factory function   here csvr is an obj of <class,_csv.reader>
    for record in csvdr:  #here record is an obj of <class,dict>
        print("-"*50)
        for k,v in record.items():
            print("{}---{}".format(k,v))
        print("-"*50)
        print(record,type(record))
