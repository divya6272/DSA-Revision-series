# Using the while loop.
# num = [5,7,3,2,6,1,5,9]
# n = 0
# m = len(num) - 1
# while n < m:
#     num[n],num[m] = num[m],num[n]
#     n += 1
#     m -= 1
# print(num)    

# Time Complexity = O(N)
# Space Complexity = O(1)       

# More Easy Way is using the slicing okay.
# num = [5,7,8,10,9,5,1]
# recover = []
# for i in range(len(num)-1,-1,-1): # In this len(num)-1 [ Is the last index [means you need to start using the last index],-1[is you need to stop in the last index],-1[is tell you how much step you need to put forward that is -1 means you need to reverse it]]
#     recover.append(num[i])
# print(recover) 

# Time Complexity = O(N)
# Space Complexity = O(N) ~ We have use the extra space which is bro recover.     

# Using the recursion-
# num = [1,10,8,6,5,3,4,100]
# n = 0
# m = len(num)-1
# def reverseanumber(n,m):
#     if n>=m:
#         return
#     num[n],num[m] = num[m],num[n]
#     reverseanumber(n+1,m-1)
# reverseanumber(0,len(num)-1)
# print(num)    

# Time Complexity = O(N/2) ~ O(N) ~ Because we are spliiting using the n and m pointers.
# Space Complexity = O(N) ~ In recursion the stack-space are there that's why.

# Problem: https://www.geeksforgeeks.org/problems/reverse-sub-array5620/1
# Solution-
# class Solution:
#     def reverse(self,arr,l,r):
#         if l>=r:
#             return
#         arr[l],arr[r] = arr[r],arr[l]
#         self.reverse(arr,l+1,r-1)
#     def reverseSubArray(arr,l,r):
#         l -= 1
#         r -= 1
#         self.reverse(arr,l,r)
#         return arr    

        
