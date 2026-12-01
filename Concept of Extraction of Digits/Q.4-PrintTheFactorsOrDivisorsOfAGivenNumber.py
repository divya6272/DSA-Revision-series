# Brute Force Solution-
# n = 10
# result = []
# for i in range(1,n+1):
#     if n%i == 0:
#         result.append(i)
# print(result,end=" ")   

# Time Complexity = O(N)
# Space Complexity = O(1)

# Better Solution-
# n = 10
# result = []
# for i in range(1,n//2+1):
#     if n%i == 0:
#         result.append(i)
# result.append(n)
# print(result,end=" ") 

# Time Complexity = O(N/2) ~ O(N)
# Space Complexity = O(N) ~ We use the extra space which is basically a result.

# Optimal Solution-
# n = 36
# num = n
# from math import sqrt
# result = []
# for i in range(1,int(sqrt(num)+1)):
#     if num % i == 0:
#         result.append(i)
#         if num // i != i:
#             result.append(num//i)
# result.sort()
# print(result,end=" ")

# Time Complexity = O(√N) & O(NlogN) ~ NlogN is the sort TC.
# Spcae Complexity = O(N)
            
                    
