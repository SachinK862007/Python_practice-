# Fibonacci Sequence of Length N 
# Read value of N from console 
N = int(input("Enter the value of N: ")) 
# Initialize first two terms 
a = 0 
b = 1 
if N <= 0: 
 print("Please enter a positive integer.") 
elif N == 1: 
 print("Fibonacci Sequence:") 
 print(a) 
else: 
 print("Fibonacci Sequence:") 
 print(a) 
 print(b) 
 for i in range(3, N + 1): 
    c = a + b 
    print(c) 
    a = b 
    b = c 