# WAP which that accepts one number and print table of its.
def table(n1):
    for i in range(1,11):
        Val1 = n1 * i
        print(Val1,end=" ")
    print("\n")
    
# WAP which that accepts one number and print sum of N natural numbers.
def SumNat(n2):
    Sum = 0
    for i in range(n2+1):
      Sum = Sum + i
    print("Sum of first n natural numbers: ",Sum)
    print("\n")

# WAP which that accepts one number and print factorial of it.
def factorial(n3):
    fact = 1
    for i in range(n3,1,-1):
        fact = i * fact 
    print(fact)
    print("\n")
    
# WAP which that accepts one number and print all even numbers till that number.
def even(n4):
    for i in range(2,n4+1,2):
        print(i,end=" ")
    print("\n")
    
# WAP which that accepts one number and print all odd numbers till that number
def odd(n5):
    for i in range(1,n5+1,2):
        print(i,end=" ")
    print("\n")

def main():
    Num1 = int(input("Enter number of which you want table:"))
    table(Num1)
    
    Num2 = int(input("Enter number to print sum of natural numbers:"))
    SumNat(Num2)
    
    Num3 = int(input("Enter number of which you want factorial:"))
    factorial(Num3)

    Num4 = int(input("Enter number till which you want to print even numbers:"))
    even(Num4)

    Num5 = int(input("Enter number till which you want to print even numbers:"))
    odd(Num5)
    

if __name__ == "__main__":
    main()