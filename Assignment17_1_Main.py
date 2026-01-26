import Assignment17_1_Arithmetic as Arithmatic

def main():
    Num1 = int(input("Enter first Number: "))
    Num2 = int(input("Enter second Number: "))

    print("addition is:",Arithmatic.Addition(Num1,Num2))
    print("Subtraction is:",Arithmatic.Subtraction(Num1,Num2))
    print("Multiplication is:",Arithmatic.Multiplication(Num1,Num2))
    print("Division is:",Arithmatic.Division(Num1,Num2))

if __name__ == "__main__":
    main()