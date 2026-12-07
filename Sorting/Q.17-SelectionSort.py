# Selection Sort- Minimum & Swap.
# array = [6,3,8,2,7]
# n = len(array)
# for i in range(n):
#     min_index = i
#     for j in range(i+1,n):
#         if array[j] < array[min_index]:
#             min_index = j
#     array[i],array[min_index] = array[min_index],array[i]
# print(array)   

# Interview Questions-
# Selection Sort is an In-Place Sorting. [You don't have to return it]
# Selection Sort is not Stable Sorting.
# Bro What is Stable Sorting- If the two values are same they maintain the original order but selection sort is not stable sorting.
# Example- [(4,A), (4,B), (2,C)]

# Here, A and B have the same value 4.

# After Selection Sort, the result can be:

# [(2,C), (4,B), (4,A)] # They don't maintain the oder that's why they are not stable.

# Maximum swap is one for the one time pass of the selection sort.
# For 5 elements:
# - Maximum passes = 4
# - Maximum swaps = 4 (N - 1)

# Comparision- How many times we compare the two elements to find the maximum.
# For 5 elements:
# n(n-1)/2
# So, total 10 comparisons.

# Problem: https://www.geeksforgeeks.org/problems/selection-sort/1
# Solution: 
# class Solution: 
#     def selectionSort(self, arr):
#         a = len(arr)
#         for i in range(a):
#             min_index = i
#             for j in range(i+1,a):
#                 if arr[j] < arr[min_index]:
#                     min_index = j
#             arr[i],arr[min_index] = arr[min_index],arr[i]     

# Time Complexity = O(n^2) ~ For the best,Average,Worse all complexities.
# Space Complexity = O(1)
        
        
                    
        
 

         
