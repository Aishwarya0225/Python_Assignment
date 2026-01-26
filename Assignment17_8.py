def Number_inc_pattern(No):
    for i in range(1,No+1):
        for j in range(1,i+1):
           print(j,end=" ")
        print("\n")

def main():
    Number = int(input("Enter number: "))
    Number_inc_pattern(Number)


if __name__ == "__main__":
    main() 