def Sum_of_factors(No):
    Sum = 0
    for i in range(1,No):
        if (No % i == 0):
            Sum = Sum + i

    return Sum


def main():
    Number = int(input("Enter number: "))
    factors = Sum_of_factors(Number)
    print(factors)
    

if __name__ == "__main__":
    main()