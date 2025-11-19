# prog to demonstrate decorator
def convertlower(cup):
    def convertdown():
        line,ul=cup()
        return ul,line.lower()
    return convertdown
def convertupper(gl):
    def convertup():
        line=gl()
        return line,line.upper()
    return convertup
@convertlower
@convertupper
def getline():
    return input("Enter a line of text:")
nl,ul,ll=getline()
print(nl,ul,ll)


