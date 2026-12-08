# Merge Sort is basically divide the array into two halves (Divide) And then first sort the smallest element (conquer) And then merge into each other in sorted manner(merge)
# Technique = Divide & Conquer

# arr = [8,3,6,2,7,1,5,4]
# def mergearray(arr,l,mid,r):
#     left = arr[l:mid+1]
#     right = arr[mid+1:r+1]
    
#     i = 0
#     j = 0
#     k = l
    
#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             arr[k] = left[i]
#             i += 1
#         else:
#             arr[k] = right[j]
#             j += 1
#         k += 1
        
#     while i < len(left):
#         arr[k] = left[i]
#         i += 1
#         k += 1
    
#     while j < len(right):
#         arr[k] = right[j]
#         j += 1
#         k += 1
        
# def mergeSort(arr,l,r):
#     if l>=r:
#         return
    
#     mid = (l + r) // 2
    
#     mergeSort(arr,l,mid)
#     mergeSort(arr,mid+1,r)
    
#     mergearray(arr,l,mid,r)
    
# mergeSort(arr,0,len(arr)-1)
# print(arr)

# Time Complexity = O(NlogN) ~ where logN is multiple. ~ how many times the array is divide into each others. 
                            # ~ Example - [8,3,6,2,7,1,5,4], In this we divide into 3 times because we have 8 elements and they divide into 2 so they multiple into 3 times. (2,4,8)
                            # And N is how many element are there which process in the array again and again 8 right. So 8log3 = 8*3 = 24  

# Space Complexity = O(N) ~ In this N is the k which is the stackspace in the recursion And in this problem we have like the left and right auxilary extra space even it is temporary.

# Problem: https://www.geeksforgeeks.org/problems/merge-sort/1
# Solution:
# class Solution:
#     def mergearray(self,arr,l,mid,r):
#         left = arr[l:mid+1]
#         right = arr[mid+1:r+1]
#         i = 0
#         j = 0
#         k = l
        
#         while i < len(left) and j < len(right):
#             if left[i] <= right[j]:
#                 arr[k] = left[i]
#                 i += 1
            
#             else:
#                 arr[k] = right[j]
#                 j += 1
#             k += 1
        
#         while i < len(left):
#             arr[k] = left[i]
#             i += 1
#             k += 1
            
#         while j < len(right):
#             arr[k] = right[j]
#             j += 1
#             k += 1
            
            
#     def mergeSort(self, arr, l, r):
        
#         if l>= r:
#             return
        
#         mid = (l+r) // 2
        
#         self.mergeSort(arr,l,mid)
#         self.mergeSort(arr,mid+1,r)
        
#         self.mergearray(arr,l,mid,r)
 
# GFG call it and give us the output.



        
        
        

    
                
                     
    
    
