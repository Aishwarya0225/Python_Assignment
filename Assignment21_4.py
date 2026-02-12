import threading
import time
      
def Sum(DataAll):
    Sum = 0
    for element in DataAll:
       Sum = Sum + element
    print("Sum of elements is :",Sum)
    
def Product(DataAll):
    product = 1
    for element in DataAll:
      product = product * element
    print("Product of elements is :",product)
     
def main():
    DataAll = []
    n = int(input("Enter number of elements: "))
    for i in range(n):
       element = int(input("Enter elements: "))
       DataAll.append(element)
    t1 = threading.Thread(target=Sum, args=(DataAll,))
    t2 = threading.Thread(target=Product, args=(DataAll,))
    t1.start() 
    t2.start() 
    t1.join()
    t2.join()

if __name__ == "__main__":
   main()