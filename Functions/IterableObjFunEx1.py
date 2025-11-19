
def dispvalues(obj):
    print("type",type(obj))
    if type(obj)==dict:
        print("-" * 50)
        for val in obj.values():
            print(val)
        print("-" * 50)
    else:
        print("-"*50)
        for val in obj:
            print(val)
        print("-"*50)

#Main program
l=[1,2,3,4]
dispvalues(l)
t=(1,2,3,4)
dispvalues(t)
s={1,2,3,4}
dispvalues(s)
dispvalues({})
dispvalues(set())
dispvalues([])
dispvalues(())
d={10:"python",20:"c",30:"cpp",40:"html"}
dispvalues(d)






