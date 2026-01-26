def Check_Number(No):
    if No>0:
        print("Positive Number")
    elif No<0:
        print("Negative Number")
    else:
        print("Zero")

def main():
     
     Number = int(input("Enter Number: "))
     Check_Number(Number)

if __name__ == "__main__":
    main()