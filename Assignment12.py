# WAP which accepts one character and print if its vowel or not.
def isVowel(ch):
    vowels = {"a", "e", "i", "o", "u"}
    ch= ch.lower()
    if ch in vowels:
        print("Character is vowel")
    else:
        print("Character is consonant")

# WAP which accepts one number and print if its factors.
def findfactors(num1):
    factors = []
    for i in range(1,num1+1):
        if (num1 % i == 0):
            factors.append(i)
    return factors

# WAP which accepts one number and print that many numbers starting from 1.
def Sequence(n):
   data = []
   for i in range(1,n+1):
       data.append(i)
   return data

# WAP which accepts one number and print that many numbers in reverse.
def seqRev(n2):
   dataRev = []
   for i in range(n2,0,-1):
       dataRev.append(i)
   return dataRev

# WAP which accept two numbers and  print Addition,Subtraction,Multiplication,Division of it.
Addition = lambda Val1 , Val2 : Val1 + Val2
Subtraction = lambda Val1 , Val2 : Val1 - Val2
Multiplication = lambda Val1 , Val2 : Val1 * Val2
Division = lambda Val1 , Val2 : Val1 / Val2

def Calculation():
    Num1 = int(input("Enter one number: "))
    Num2 = int(input("Enter Second number: "))
    add = Addition(Num1,Num2)
    print("Addition is :",add)
    sub = Subtraction(Num1,Num2)
    print("Subtraction is :",sub)
    mult = Multiplication(Num1,Num2)
    print("Multiplication is :",mult)
    div = Division(Num1,Num2)
    print("Division is :",div)
def main():
    character= input("Enter one character: ")
    isVowel(character)

    Number1= int(input("Enter one number of which you want to check factors: "))
    Result = findfactors(Number1)
    print("factors of numers is :",Result)

    
    Num3 = int(input("Enter till which you want to print number: "))
    Seq = Sequence(Num3)
    print(*Seq,sep=" ")

    Num4 = int(input("Enter till which you want to print number in reverse sequence:"))
    SeqRev = seqRev(Num4)
    print(*SeqRev,sep=" ")

    print("Enter two numbers for calculation.")
    Calculation()

if __name__ == "__main__":
    main()