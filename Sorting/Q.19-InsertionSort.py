# Inseertion Sort- when we take a value to insert into an sorted array this is called insertion sorted.
# arr=[4,1,9]
# n = len(arr)
# for i in range(1,n):
#     key = arr[i]
#     j = i - 1
#     while j>= 0 and arr[j] > key:
#         arr[j+1] = arr[j]
#         j -= 1
#     arr[j+1] = key    
# print(arr)    

# Problem: https://www.geeksforgeeks.org/problems/insertion-sort/1
# Solution:
# class Solution:
#     def insertionSort(self, arr):
#         n = len(arr)
#         for i in range(1,n):
#             key = arr[i]
#             j = i - 1
#             while j>=0 and arr[j] > key:
#                 arr[j+1] = arr[j]
#                 j -= 1
#             arr[j+1] = key    

# Insertion Sort is stable.
# Insertion Sort is in-place sorting.
# Time Complexity = O(2^n) for average/worst case.
# Time Complexity = O(N) fro the best case.
# Space Complexity = O(1)
