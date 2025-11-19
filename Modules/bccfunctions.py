def d2b():
    x = input("Enter the Decicmal Value:")
    print("Binary Value of {} is {}".format(x, bin(int(x))))
def d2o():
    x = input("Enter the Decicmal Value:")
    print("Octal Value of {} is {}".format(x, oct((int(x)))))
def d2h():
    x = input("Enter the Decicmal Value:")
    print("HexaDecimal Value of {} is {}".format(x, hex((int(x)))))
def b2d():
    x = input("Enter the Binary Value:")
    print("Decimal of {} is {}".format(x, int(x, 2)))
def b2o():
    x = input("Enter the Binary Value:")
    print("Octal Value of {} is {}".format(x, oct(int(x, 2))))
def b2h():
    x = input("Enter the Binary Value:")
    print("HexaDecimal Value of {} is {}".format(x, hex(int(x, 2))))
def o2d():
    x = input("Enter the Octal Value:")
    print("Decimal Value of {} is {}".format(x, int(x, 8)))
def o2b():
    x=input("Enter the Octal Value:")
    print("Decimal Value of {} is {}".format(x,int(x,8)))
    print("Binary Value of {} is {}".format(x,bin(int(x,8))))
def o2h():
    x = input("Enter the Octal Value:")
    print("HexaDecimal Value of {} is {}".format(x, hex(int(x, 8))))
def h2d():
    x = input("Enter the Hexa value:")
    print("Decimal value of {} is {}".format(x, int(x, 16)))
def h2b():
    x = input("Enter the Hexa value:")
    print("Binary Value of {} is {}".format(x, bin(int(x, 16))))
def h2o():
    x = input("Enter the Hexa value:")
    print("Octal Value of {} is {}".format(x, oct(int(x, 16))))