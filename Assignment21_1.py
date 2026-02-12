import threading
import time
def is_Prime(num):
    if num <= 1:
      return False
    else:
      for i in range(2,num-1):
        if num % i == 0:
          return False
        return True
      
def Prime(DataAll):
    print("Prime Numbers")
    for element in DataAll:
       if is_Prime(element):
          print(element)

def NonPrime(DataAll):
    print("Non Prime Numbers")
    for element in DataAll:
       if not is_Prime(element):
          print(element)
     
def main():
    DataAll = []
    n = int(input("Enter number of elements: "))
    for i in range(n):
       element = int(input("Enter elements: "))
       DataAll.append(element)
    t1 = threading.Thread(target=Prime, args=(DataAll,))
    t2 = threading.Thread(target=NonPrime, args=(DataAll,))
    t1.start() 
    t2.start() 
    t1.join()
    t2.join()

if __name__ == "__main__":
   main()