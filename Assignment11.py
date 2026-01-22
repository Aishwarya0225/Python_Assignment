# Question1 WAP which accepts one number and checks whether its prime or not.

num = int(input("Enter number:"))

if num <= 1:
    print("Its not a prime number")
else:
    for i in range(2,num-1):
      if num % i == 0:
        print("Its not a prime number")
        break
    else:
        print("Its a prime number")

# Question2 WAP which accepts one number and print the count of digits in it.
Num1 = int(input("Enter number:"))
Count = 0
Num1 = abs(Num1)
while (Num1>0):
    Num1 = Num1 // 10
    Count = Count +1
print("Count of digits in number is",Count)

# Question3 WAP which accepts one number and print sum of it
number = input("Enter number:")
sum = 0
temp = int(number)
for i in range(len(number)):
 rem = temp % 10
 temp =int(temp/10)
 sum = sum + rem
print("Sum of digit : ",sum)

# Question4,5 WAP which accepts one number and print reverse of it and also print if its palindrome or not
Var1 = input("Enter number: ") 
rev = 0
t = int(Var1)
for i in range(len(Var1)):
   rem = t % 10
   rev = rev * 10 + rem
   t = t // 10
print("reverse numer is: ",rev)

if str(rev) == Var1:
   print("Number is palindrome")
else:
   print("Number is not palindrome")



