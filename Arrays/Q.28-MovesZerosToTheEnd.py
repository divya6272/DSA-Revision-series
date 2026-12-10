# arr = [0,12,13,0,0,45,16]
# def ZerosToTheEnd(arr):
#     result = []
#     for i in range(len(arr)):
#         if arr[i] != 0:
#             result.append(arr[i])
#     for i in range(len(arr)-len(result)):
#         result.append(0)
#     return result
# print(ZerosToTheEnd(arr))   

# Time Complexity = O(2N) ~ O(N) 
# Space Complexity = O(N) ~ Because we use the extra space which is result.

# Problem: https://leetcode.com/problems/move-zeroes/description/
# Solution:
# class Solution:
#     def moveZeroes(self,nums: list[int]) -> None:
#         i = 0
#         for j in range(len(nums)):
#             if nums[j] != 0:
#                 nums[j],nums[i] = nums[i],nums[j]
#                 i += 1         
                              
