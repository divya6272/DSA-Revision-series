# arr = [1,1,2,2,3,3,4,4]
# def RemoveDuplicates(arr):
#     if not arr:     # Edge Case.
#         return 0
#     left = 0
#     for right in range(1,len(arr)):
#         if arr[right] != arr[left]:
#             left += 1
#             arr[left] = arr[right]
#     return left + 1
# k = RemoveDuplicates(arr)
# print("Total Unique Elements in the array",k)
# print("The Unique Elements are",arr[:k])

# Time Complexity = O(N) ~ Because all the iteration is perfromed.
# Space Complexity = O(1)

# Problem: https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/
# Solution:
# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         if not nums:
#             return 0
#         left = 0
#         for right in range(1,len(nums)):
#             if nums[right] != nums[left]:
#                 left += 1
#                 nums[left] = nums[right]
#         return left + 1
  
        
