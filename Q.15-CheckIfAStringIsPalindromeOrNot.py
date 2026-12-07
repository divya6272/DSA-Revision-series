# s = "nitin"
# left = 0
# right = len(s) - 1
# while left < right:
#     if s[left] != s[right]:
#         print("False")
#         break
#     left += 1
#     right -= 1
# else:
#     print("True")

# Time Complexity = O(N/2) ~ O(N)
# Space Complexity = O(1)

# Using the recursion-
# s = "ABCDDCBA"
# def checkpalindrome(s,left,right):
#     if left >= right:
#         return True
#     if s[left] != s[right]:
#         return False
#     return checkpalindrome(s,left+1,right-1)
# print(checkpalindrome(s,0,len(s)-1))

# Time Complexity = O(N/2) ~ O(N)
# Space Complexity = O(N) ~ Because Recursion uses the extra space which is stackspace.

# Problem: https://www.geeksforgeeks.org/problems/palindrome-string0817/1
# Solution:
# class Solution:
#     def palindrome(self,s,l,r):
#         if l >= r:
#             return True
#         if s[l] != s[r]:
#             return False
#         return self.palindrome(s,l+1,r-1)   
        
#     def isPalindrome(self, s):
#         return self.palindrome(s,0,len(s)-1)

   
    
    
    
    
