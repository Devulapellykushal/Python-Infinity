# program for checking type of number
dobj={0:"Zero",1:"One",2:"Two",3:"Three",4:"Four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",-2:"-TWO",-3:"-THREE",-4:"-FOUR",-5:"-FIVE",-6:"-SIX",-7:"-SEVEN",-8:"-EIGHT",-9:"-NINE"}
d=int(input("Enter a digit:"))
res=dobj.get(d) if dobj.get(d)!=None else "+ve number" if d>0 else "-ve number"
print("{} is {}".format(d,res))