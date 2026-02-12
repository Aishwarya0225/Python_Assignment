import threading
import functools 
Maximum = lambda X, Y : max(X,Y)
Minimum = lambda X, Y : min(X,Y)

def Max(DataAll):
    Result = functools.reduce(Maximum,DataAll)
    print("Maximum number is:",Result)

def Min(DataAll):
    Result = functools.reduce(Minimum,DataAll)
    print("Minimum number is:",Result)
    
     
def main():
    DataAll = []
    n = int(input("Enter number of elements: "))
    for i in range(n):
       element = int(input("Enter elements: "))
       DataAll.append(element)
    t1 = threading.Thread(target=Max, args=(DataAll,))
    t2 = threading.Thread(target=Min, args=(DataAll,))
    t1.start() 
    t2.start() 
    t1.join()
    t2.join()
  

if __name__ == "__main__":
   main()