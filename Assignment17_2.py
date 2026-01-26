def star_pattern(No):
    for i in range(No):
        print("* "*No,end="\n")


def main():
    Number = int(input("Enter number: "))
    star_pattern(Number)


if __name__ == "__main__":
    main() 