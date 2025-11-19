# write a python program which will read employee records from file(emp.data)
# where it contains employee records
import pickle
with open("new.data","rb") as file:
    while True:
        try:
            record=pickle.load(file) #EOFError end of file error:ran out of input
            for val in record:
                print("{}".format(val), end="\t")
            print()
        except EOFError:
            print("*************************************************")
            break




