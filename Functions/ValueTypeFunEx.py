

def decidetype(x):
    if type(x)==int:
        print("{} is int type".format(x))
    elif type(x) == float:
        print("{} is float type".format(x))
    elif type(x) == complex:
        print("{} is complex type".format(x))
    elif type(x) == bool:
        print("{} is bool type".format(x))
    elif type(x) == str:
        print("{} is str type".format(x))
    elif type(x) == bytes:
        print("{} is bytes type".format(x))
    elif type(x) == bytearray:
        print("{} is bytearray type".format(x))
    elif type(x) == range:
        print("{} is range type".format(x))
    elif type(x) == list:
        print("{} is list type".format(x))
    elif type(x) == tuple:
        print("{} is tuple type".format(x))
    elif type(x) == set:
        print("{} is set type".format(x))
    elif type(x) == frozenset:
        print("{} is frozenset type".format(x))
    elif type(x) == dict:
        print("{} is dict type".format(x))
    else:
        print("Its none type ")


# Main program
decidetype(10)
decidetype(10.2)
decidetype(2+3j)
decidetype(True)
decidetype("PYTHON")
decidetype(bytes([10,20,30]))
decidetype(bytearray([10,20,30]))
decidetype(range(0,12,1))
decidetype([1,2,3])
decidetype((1,2,3,4))
decidetype({2,3,4})
decidetype(frozenset({1,2,4}))
decidetype({1:2,2:3})


