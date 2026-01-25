
# WAP which contain one function Display() that prints "Jay Ganehsh" on console
def Display():
    print("Jai Ganesh")

# WAP which contain one function ChkGreater() that accepts two numbers and print greater number.
def ChkGreater(Val1,Val2):
    if Val1>Val2:
        print("Greater number is:",Val1)
    else:
        print("Greater number is:",Val2)

# WAP which that accepts one number and square of it.
def Sqr(No):
    square = No * No
    print("Square of number is: ",square)

# WAP which that accepts one number and cube of it
def Cube(No1):
    C = No1 ** 3
    print("Cube of number is: ",C)

# WAP which that accepts one number and checks if its divible by 3 and 5.
def divisible(No2):
    if (No2 % 3 == 0 and No2 % 5 == 0):
        print("Number is divisile by 3 and 5")

def main():
    Display()
    ChkGreater(16,20)
    Sqr(2)
    Cube(3)
    divisible(15)



if __name__ == "__main__":
    main()