# Fibonacci Series- Is the every number is the sum of the previous two number.

# Print the Fibonacci series up to N terms-
# n = 7
# a,b = 0,1
# for i in range(n):
#     print(a,end=" ")
#     a,b = b, a+b

# Find the Nth Fibonacci number-
# n = 6
# a,b = 0,1
# for i in range(n):
#     a,b = b, a+b
# print(a) 

# Find the sum of the first N fibonacci number-
# n = 5
# a,b = 0,1
# total = 0
# for i in range(n):
#     total += a
#     a,b = b, a+b
# print(total)  

# Print Fibonacci numbers within a given range-
# start = 3
# end = 22
# a, b = 0,1
# while a<end:
#     if a>= start:
#         print(a,end=" ")
#     a,b = b, a + b

# Check whether a number belongs to Fibonacci series-
# n = 13
# a,b = 0,1
# while a < n:
#     a,b = b, a+b
# if a == n:
#     print("The number is there in the series")
# else:
#     print("No number is there in the series")   

# Time Complexity for the loop- O(N)
# Space Complexity for the loop- O(1) 

# Find the first N Fibonacci numbers using recursion-
# def firstNthFibonacci(n,a,b):
#     if n == 0:
#         return 0
#     print(a,end="")
#     return firstNthFibonacci(n-1,b,a+b)
# firstNthFibonacci(7,0,1)

# Find the Nth Fibonacci number using recursion-
# def fibonacciNth(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacciNth(n-1) + fibonacciNth(n-2)
# print(fibonacciNth(10))

# Problem: https://leetcode.com/problems/fibonacci-number/
# Solution: Same as previous solution use self only because they have class.

# Find the sum of Fibonacci number using the Recursion-
# def sumoffibonaccinumber(n,a=0,b=1):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return a + sumoffibonaccinumber(n-1,b,a+b)
# print(sumoffibonaccinumber(4))

# Inteview Question: Why is recursive Fibonacci ineffcient?
# Because it uses the same Fibonacci values multiple times.
# Example of this Question: for Fibonacci(4) calculate we use the fibonacci(2) more than onces.

# Time Complexity = O(2^n)
# Space Complexity = O(N) ~ where N is the extra Stackspace.

  
    
           
        
      

