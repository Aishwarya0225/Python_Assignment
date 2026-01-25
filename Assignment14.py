square = lambda x : x**2
cube = lambda x : x ** 3
Max_Min = lambda x1,y1 : (x1>y1)
check_even = lambda x2 : (x2 % 2 == 0)
check_odd = lambda x2 : (x2 % 2 != 0)
divisible_by_five = lambda x3 : (x3 % 5 == 0)       
addition = lambda x,y : x + y
multiplication = lambda x,y : x * y
find_max = lambda a, b, c: max(a, b, c)



def main():
    No1 = int(input("Enter number for which you want to find square: "))
    sqr = square(No1)
    print("Square is :",sqr)

    No2 = int(input("Enter number for which you want to find cube: "))
    cub = cube(No2)
    print("Cube is :",cub)
    
    Num1 = int(input("Enter first number : "))
    Num2 = int(input("Enter second number: "))
    
    if Num1 == Num2:
        print("Both numbers are same")
    else:
        Ret = Max_Min(Num1,Num2)
        if Ret ==True:
           print("Maximum number is :",Num1)
           print("Minimun number is :",Num2)
        else:
           print("Maximum number is :",Num2)
           print("Minimun number is :",Num1)
    
    No3 = int(input("Enter number for you want to check if its even: "))
    Ret = check_even(No3)
    print(Ret)

    No4 = int(input("Enter number for you want to check if its odd: "))
    Ret = check_odd(No4)
    print(Ret)

    No5 = int(input("Enter number for you want to check if its divisible by 5: "))
    Ret = divisible_by_five(No5)
    print(Ret)

    Num3 = int(input("Enter first number for addition :"))
    Num4 = int(input("Enter second number for addition :"))
    add = addition(Num3,Num4)
    mult = multiplication(Num3,Num4)
    print("Addition is :",add)
    print("Multiplication is :",mult)
    
    Val1 = int(input("Enter first number: "))
    Val2 = int(input("Enter second number: "))
    Val3 = int(input("Enter third number: "))
    largest = find_max(Val1,Val2,Val3)
    print("Largest number is: ",largest)
    
if __name__ == "__main__":
    main()