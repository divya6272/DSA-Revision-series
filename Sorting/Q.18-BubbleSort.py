# BubbleSort- Is Compare the adjacent elements and swap if they are not sorted.- Adjacent means next to each other or Consecutive.
# array=[10,9,8,7,6,6,5,3,2,1]
# n = len(array)
# for i in range(n):
#     is_swap = False
    
#     for j in range(n-i-1):
#         if array[j] > array[j+1]:
#             array[j],array[j+1]=array[j+1],array[j]
#             is_swap = True
#     if not is_swap:
#         break        
# print(array)  

# Problem: https://www.geeksforgeeks.org/problems/bubble-sort/1 
# Solution: 
# class Solution:
#     def bubbleSort(self,arr):
#         n = len(arr)
#         for i in range(n):
#             is_swap = False
            
#             for j in range(n-i-1):
#                 if arr[j] > arr[j+1]:
#                     arr[j],arr[j+1]=arr[j+1],arr[j]
#                     is_swap = True
#             if not is_swap:
#                 break

# Bubble Sort is stable. 
# Bubble Sort is In-Place sorting Algorithm.
# Bubble Sort makes the largest element in the end.
# Bubble Sort uses the Swapping for like make the time complexity O(N).

# Time Complexity[Best Case]= O(N) ~ Using the Swapping for the best Time.
# Time Complexity[Average/Worst Case] = O(N^2) 
# Space Complexity = O(1)
        
