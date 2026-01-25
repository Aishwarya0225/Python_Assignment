from functools import reduce

square = lambda x : x**2
check_even = lambda x2 : (x2 % 2 == 0)
check_odd = lambda x2 : (x2 % 2 != 0)
addition = lambda x,y : x + y
len5 = lambda x : len(x)>5
divisible_by_five_three = lambda x3 : (x3 % 3 == 0)  or (x3 % 5 == 0) 
product = lambda x,y : x * y
maximum = lambda x,y : x if x>y else y




def main():
    #To print square
    n = int(input("Enter number of elemnents:"))
    Data=[]
    for i in range(n):
        Element = int(input("Enter element: "))
        Data.append(Element)
    SquareData = list(map(square,Data))
    print(SquareData)
    
    #To check even and odd and print count of even numbers
    n1 = int(input("Enter number of elemnents :"))
    Data1=[]
    for i in range(n1):
        Element = int(input("Enter element: "))
        Data1.append(Element)
    even = list(filter(check_even,Data1))
    print("Even numbers:",even)
    print("Count of even numbers: ",len(even))
    odd = list(filter(check_odd ,Data1))
    print("Odd numbers:",odd)

# To print addition of elements in the list
    n2 = int(input("Enter number of elemnents :"))
    Data2=[]
    for i in range(n2):
        Element = int(input("Enter element: "))
        Data2.append(Element)
    Add = reduce(addition,Data2)
    print("Addition is: ",Add)

# to print string in the length which is greater than 5
    n3 = int(input("Enter number of strings :"))
    Data3=[]
    for i in range(n3):
        Element = input("Enter string: ")
        Data3.append(Element)
    String_len = list(filter(len5,Data3))
    print("Strings which length is greater that 5: ",String_len)

# To print numbers of elements which is divisible by 3 and 5
    n4 = int(input("Enter number of elemnents :"))
    Data4=[]
    for i in range(n4):
        Element = int(input("Enter element: "))
        Data4.append(Element)
    Res = list(filter(divisible_by_five_three,Data4))
    print("Elemnts which is divisible by 3 and 5 are: ",Res)

# To print product of elements in the list
    n5 = int(input("Enter number of elemnents :"))
    Data5=[]
    for i in range(n5):
        Element = int(input("Enter element: "))
        Data5.append(Element)
    Res = reduce(product,Data5)
    print("The products of elements is: ",Res)

# To print maximum number in the list
    n6 = int(input("Enter number of elemnents :"))
    Data6=[]
    for i in range(n6):
        Element = int(input("Enter element: "))
        Data6.append(Element)
    Res = reduce(maximum,Data6)
    print("The maximum number : ",Res)


    
    

if __name__ == "__main__":
    main()
