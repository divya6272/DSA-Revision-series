# Quick Sort- First select the pivot and arrange the pivot in it's correct position and then sort the array using the pivot as pivot's smaller element in the left and higher element in the right.
# Quick Sort is in-place sorting because they don't use the extra any pointer to solve the problem.

# arr = [2,1,6,10,4,1,3,9,7]
# def partition(arr,low,high):
#     pivot = arr[high]
#     i = low - 1
    
#     for j in range(low,high):
#         if arr[j] < pivot:
#             i+= 1
#             arr[i],arr[j] = arr[j],arr[i]
#     arr[i+1],arr[high] = arr[high],arr[i+1]
#     return i+1

# def quickSort(arr,low,high):
#     if low < high:
#         pie = partition(arr,low,high)
        
#         quickSort(arr,low,pie-1)
#         quickSort(arr,pie+1,high)
# quickSort(arr,0,len(arr)-1)    
# print(arr) 

# Time Complexity = O(NlogN) ~ Best and Average Case.
# Time Complexity = O(N^2) ~ Because bro if we have a sorted array and pivot is high so we have this formula - (n-1),(n-2),(n-3) so that why.
# Space Complexity = O(N) and Average Auxilary space = O(NlogN)

# Problem: https://www.geeksforgeeks.org/problems/quick-sort/1
# Solution:
# class Solution:
    
#     def partition(self, arr, low, high):
        
#         pivot = arr[high]
#         i = low - 1
        
#         for j in range(low,high):
#             if arr[j] < pivot:
#                 i+= 1
#                 arr[i],arr[j] = arr[j],arr[i]
#         arr[i+1],arr[high] = arr[high], arr[i+1]
#         return i+1
        
#     def quickSort(self, arr, low, high):
#         if low < high:
#             pie = self.partition(arr,low,high)
            
#             self.quickSort(arr,low,pie-1)
#             self.quickSort(arr,pie+1,high)
            
            

