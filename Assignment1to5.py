from sys import getsizeof
#WAP to display Value, Type, Memory address
print("WAP to display Value, Type, Memory address")

x = 1
y = 1.7
z = "Jai Ganesh"
print("value of x is: ",x,".Type of x is : ",type(x),".Memory address x: ",id(x))
print("value of y is: ",y,".Type of y is : ",type(y),".Memory address y: ",id(y))
print("value of z is: ",z,".Type of z is : ",type(z),".Memory address z: ",id(z))

print(50*"-")

#WAP that accepts two numbers from user and print their Addition Subtraction Multiplication Devision
print("Accepts two numbers from user and print their Addition Subtraction Multiplication Devision")

Num1 = int(input("Enter first number:"))
Num2 = int(input("Enter second number:"))
add = Num1 + Num2
sub = Num1 - Num2
mult = Num1 * Num2
print("Addition is :",add)
print("Subtraction is :",sub)
print("Multiplication is :",mult)
if (Num2 > 0):
  div = Num1 / Num2
  print("Division is :",div)
else:
  print("Division by zero is not allowed")

print(50*"-")

#WAP To take users name, age, and Display: Hello <name>,you will turn <age+1> next year.
print("To take users name, age, and Display: Hello <name>,you will turn <age+1> next year")

name = (input("Enter your name: "))
age = int(input("Enter your age : "))
nyage = age + 1
print("Hello ",name,", you will turn ",nyage," next year.")

print(50*"-")

#WAP to display Data Type, Memory address, Size in bytes of variable
print("To display Data Type, Memory address, Size in bytes of variable")

var = 4
print("Data Type of variable:",type(var))
print("Memory addres of variable:",id(var))
print("Size of variable:",getsizeof(var))

print(50*"-")

#WAP to display multiplication of numbers using user define function
print("To display multiplication of numbers using user define function")

def multiplication(val1, val2):
    mult = val1 * val2
    return mult
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
Result = multiplication(num1, num2)
print("Multiplication of two numbers is:",Result)



