# a=[1,2,3,4,5]
# b=[1,2,3,6,7]
# def UnionOf2(a,b):
#     n = 0
#     m = 0
#     result = []
#     while n < len(a) and m < len(b):
#         if a[n] < b[m]:
#             if not result or result[-1] != a[n]:
#                 result.append(a[n])
#             n += 1        
#         elif a[n] > b[m]:
#             if not result or result[-1] != b[m]:
#                 result.append(b[m])
#             m += 1
#         else:
#             if not result or result[-1] != a[n]:
#                 result.append(a[n])
#             n += 1
#             m += 1
#     while n < len(a):
#         if not result or result[-1] != a[n]:
#             result.append(a[n])
#         n += 1
#     while m < len(b):
#         if not result or result[-1] != b[m]:
#             result.append(b[m])
#         m += 1
#     return result
# print(UnionOf2(a,b))  

# Time Complexity = O(N+M)
# Space Complexity = O(N+M)

# Problem: https://www.geeksforgeeks.org/problems/union-of-two-sorted-arrays-1587115621/1
# Solution:
# class Solution:
#     def findUnion(self, a, b):
#         n = 0
#         m = 0
#         result = []
#         while n < len(a) and m < len(b):
#             if a[n] < b[m]:
#                 if not result or result[-1] != a[n]:
#                     result.append(a[n])
#                 n+= 1
#             elif a[n] > b[m]:
#                 if not result or result[-1] != b[m]:
#                     result.append(b[m])
#                 m += 1
#             else:
#                 if not result or result[-1] != a[n]:
#                     result.append(a[n])
#                 n += 1
#                 m += 1
#         while n < len(a):
#                 if not result or result[-1] != a[n]:
#                     result.append(a[n])
#                 n += 1
#         while m < len(b):
#                 if not result or result[-1] != b[m]:
#                     result.append(b[m])
#                 m += 1
#         return result        
                    
                
                        
    
        



                                  
                                     
                        
