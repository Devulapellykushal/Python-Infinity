s="""   =======================================================
			Base Conversion Calculator
			=======================================================
					1. D to B
					2. D to O
					3. D to H
					------------
					4. B to D
					5. B to O
					6. B to H
					-------------
					7. O to D
					8. O to B
					9. O to H
					------------
					10. H to D
					11. H to B
					12. H to O
			===================================================="""
print(s)
ch=int(input("Enter the choice:"))
match ch:
    case 1|2|3:
        x=input("Enter the Decicmal Value:")
        print("Binary Value of {} is {}".format(x,bin(int(x))))
        print("Octal Value of {} is {}".format(x,oct((int(x)))))
        print("HexaDecimal Value of {} is {}".format(x,hex((int(x)))))
    case 4|5|6:
        x=input("Enter the Binary Value:")
        print("Decimal of {} is {}".format(x,int(x,2)))
        print("Octal Value of {} is {}".format(x,oct(int(x,2))))
        print("HexaDecimal Value of {} is {}".format(x,hex(int(x,2))))
    case 7|8|9:
        x=input("Enter the Octal Value:")
        print("Decimal Value of {} is {}".format(x,int(x,8)))
        print("Binary Value of {} is {}".format(x,bin(int(x,8))))
        print("HexaDecimal Value of {} is {}".format(x,hex(int(x,8))))
    case 10 | 11 | 12:
        x = input("Enter the Hexa value:")
        print("Decimal value of {} is {}".format(x, int(x, 16)))
        print("Binary Value of {} is {}".format(x, bin(int(x, 16))))
        print("Octal Value of {} is {}".format(x, oct(int(x, 16))))
    case _:
        print("The Entered Input is Wrong Option")

