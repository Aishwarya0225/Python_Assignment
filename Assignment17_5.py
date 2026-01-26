def check_prime(No):
    
  if No <= 1:
    print("Its not a prime number")
  else:
    for i in range(2,No-1):
      if No % i == 0:
        print("Its not a prime number")
        break
    else:
        print("Its a prime number")


def main():
    Number = int(input("Enter number: "))
    factors = check_prime(Number)
    

if __name__ == "__main__":
    main()