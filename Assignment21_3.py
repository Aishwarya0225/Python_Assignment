import threading
import functools 
Counter = 0
Lock = threading.Lock()
def Counter_Op(increment):
    global Counter
    for i in range(increment):
      with Lock:
        Counter = Counter + 1
    
     
def main():
    thread = []
    n = int(input("Number of threads: "))
    inc_per_thread = int(input("Enter Increment per thread:"))
    for i in range(n):
      t1 = threading.Thread(target=Counter_Op, args=(inc_per_thread,))
      thread.append(t1)
      t1.start() 
    for t1 in thread:
       t1.join()
    print("Final count is:",Counter)

if __name__ == "__main__":
   main()