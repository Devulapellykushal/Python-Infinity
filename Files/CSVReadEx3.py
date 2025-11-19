import csv
with open("/Users/devulapellykushalkumarreddy/PycharmProjects/CSV/student.csv","r") as fp:
    csvr=csv.reader(fp)
    print("*" * 50)
    for record in csvr:  # here record is an object of <class,dict>
        for val in record:
            print("{}".format(val), end="\t\t\t\t")
        print()
    print("*" * 50)