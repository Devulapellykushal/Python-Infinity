#Program for Demonstrating the NEED of Inheritance
# InhProgEx1.py
class C1:
    def disp1(self):
        print("C1----->disp()")
class C2(C1):
    def disp2(self):
        print("C2----->disp()")
class C3(C2):
    def disp3(self):
        print("C2----->disp()")
#Main Program
o3=C3()
o3.disp1()
o3.disp2()
o3.disp3()
