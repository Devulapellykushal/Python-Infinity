#finding biggest of 2 numbers and check for equality by using anonymous functions
#using normal function
# def findmax(a,b):
#     if a>b:
#         return a
#     elif b>a:
#         return b
#     elif a==b:
#         return "same"
#
# res=findmax(1,2)
# print(res)

#using lambda number

maxtwo=lambda k,v:k if k>v else v if v>k else "Both are equal"

a=int(input("Enter a:"))
b=int(input("Enter b:"))
print(maxtwo(a,b))
