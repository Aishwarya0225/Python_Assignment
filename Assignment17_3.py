def calculate_factorial(No):
    temp = 1
    for i in range(1,No+1):
        temp = temp * i
    return temp


def main():
    Number = int(input("Enter number: "))
    factorial = calculate_factorial(Number)
    print(factorial)
    

if __name__ == "__main__":
    main()