#Program for Obtaining +ve Elements from list of values using filter function

positive=lambda a: True if a>0 else False # Anonymous Function Defintion
negative=lambda a: True if a<0 else False


lst=[int(val) for val in input("Enter space seperated values").split()]
bro=list(filter(positive,lst))
code=list(filter(negative,lst))
print(bro,code)