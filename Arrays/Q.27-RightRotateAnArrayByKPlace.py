# arr=[1,2,3,4,5,6,7,8]
# k = 4
# def KPlacerotate(arr,k):
#     a = len(arr)
#     k = k % a   # Rotation faltu nhi chale isliye ye limit lagaye hai.
#     if a == 0:
#         return arr
#     temp = arr[a-k:]
#     for i in range(a-k-1,-1,-1):
#         arr[i+k] = arr[i]
#     for i in range(k):
#         arr[i] = temp[i]
#     return arr
# print(KPlacerotate(arr,k))  

# Time Complexity = O(K+N) ~ O(N) ~ k is the smallest time so avoiding the lower bound not affecting our time complexity.
# Space Complexity = O(K) ~ where k is the extra space in this code that is temp.

# Problem: https://leetcode.com/problems/rotate-array/description/
# Solution:
# class Solution:
#     def rotate(self, nums: list[int], k: int) -> None:
#         n = len(nums)
#         if n == 0:
#             return nums
#         k = k % n
#         temp = nums[n-k:]
#         for i in range(n-k-1,-1,-1):
#             nums[i+k] = nums[i]
#         for i in range(k):
#             nums[i] = temp[i]
#         return nums            


        

      
