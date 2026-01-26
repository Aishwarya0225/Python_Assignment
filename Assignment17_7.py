def numeric_pattern(No):
    for i in range(1,No+1):
        for j in range(1,No+1):
           print(j,end=" ")
        print("")


def main():
    Number = int(input("Enter number: "))
    numeric_pattern(Number)


if __name__ == "__main__":
    main() 