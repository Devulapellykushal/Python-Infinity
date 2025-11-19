# Fahrenheit to Celcius: C = (F-32) (5/9)
# Fahrenheit to Kelvin: K = (F-32) (5/9) + 273.15
# Celsius to Fahrenheit: F = C(9/5) + 32
# Celsius to Kelvin: K = C + 273.15
# Kelvin to Celcius: C = K - 273.15
# Kelvin to Fahrenheit: F = (K-273.15) (9/5) + 32
print("="*50)
s="""
*********************************************************************
					Temprature Conversion Calculator
*********************************************************************
						1. F to C
						2. F to K
						3. C to F
						4. C to K
						5. K to F
						6. K to C
						7. Exit
*********************************************************************
"""
print(s)
ch=int(input((" Enter your choice: ")))
print("="*50)
match ch:
    case 1|2:
        print("Enter the temperature of F:")
        f=float(input())
        c= (f-32)*(5/9)
        k = (f - 32) * (5 / 9) + 273.15
        print("F to C is {}".format(c))
        print("F to K is {}".format(k))
    case 3|4:
        print("Enter the temperature of C:")
        c = float(input())
        f = c*(9/5) + 32
        k = c + 273.15
        print("C to F is {}".format(f))
        print("C to K is {}".format(k))
    case 5 | 6:
        print("Enter the temperature of K:")
        k = float(input())
        c = k - 273.15
        f = (k - 273.15)*(9 / 5) + 32
        print("K to F is {}".format(f))
        print("K to C is {}".format(c))


