def Divible_by_five(No1):
    Ret = No1 % 5 == 0
    return Ret

def main():
     
     Number1 = int(input("Enter Number which you want to check if its divisible by 5: "))
     Result = Divible_by_five(Number1)
     print(Result)


if __name__ == "__main__":
    main()