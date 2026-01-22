# Area of rectangle
AORec = lambda l,h : (l*h)
# Area of circle
AOCir = lambda r : (3.14*r*r)
# Decimal to binary
def decimal_to_binary(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n = n // 2
    return binary
# marks to grade conversion
def marks_to_grade(marks):
    if 0 <= marks <= 100:
        if marks >= 75:
            grade = 'Distinction'
        elif marks >= 60:
            grade = 'First Class'
        elif marks >= 50:
            grade = 'Second Class'
        else:
            grade = 'Fail'
        print("Grade:",grade)
    else:
        print("Invalid marks. Please enter a value between 0 and 100.")
  


def main():
    length = int(input("Enter length of rectangle:"))
    height =int(input("Enter height of rectangle:"))
    AreaOfRectangle = AORec(length,height)
    print("Area of rectngle is: ",AreaOfRectangle)

    radius =int(input("Enter radius of circle:"))
    AreaOfCircle = AOCir(radius)
    print("Area of circle is: ",AreaOfCircle)

    decimalNumber = int(input("Enter the number for which you want to print binary equivalent:"))
    binary_is = decimal_to_binary(decimalNumber)
    print("Binary equivalent of ",decimalNumber," is:",binary_is)

    m = float(input("Enter marks of student:"))
    Grade = marks_to_grade(m)
    
if __name__ == "__main__":
    main()