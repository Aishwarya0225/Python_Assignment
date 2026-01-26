def Sum_of_digit(a):
   
    sum = 0
    temp = int(a)
    for i in range(len(a)):
      rem = temp % 10
      temp =int(temp/10)
      sum = sum + rem
    return sum

def main():
    Number = input("Enter Number:")
    Result =Sum_of_digit(Number)
    print(Result)


if __name__ == "__main__":
    main()