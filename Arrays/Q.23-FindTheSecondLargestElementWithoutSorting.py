# arr= [12,19,20,30,45,67,89,34]
# def SecondLargest(arr):
#     largest = float('-inf')
#     second_largest = float('-inf')
    
#     for i in range(len(arr)):
#         if arr[i] > largest:
#             second_largest = largest
#             largest = arr[i]
            
#         elif arr[i] > second_largest and arr[i] != largest:
#             second_largest = arr[i]
#     if second_largest == float('-inf'):
#         return -1
#     return second_largest
# print(SecondLargest(arr))       

# Time Complexity = O(N)
# Space Complexity = O(1)

# Problem: https://www.naukri.com/code360/problems/ninja-and-the-second-order-elements_6581960
# Solution: 
# n = 5
# arr = [1,2,3,4,5]
# def getSecondOrderElements(n,arr):
#     largest = float('-inf')
#     second_largest = float('-inf')
    
#     smallest = float('inf')
#     second_smallest = float('inf')
    
#     for i in range(len(arr)):
#         if arr[i] > largest:
#             second_largest = largest
#             largest = arr[i]   
#         elif arr[i] > second_largest and arr[i] != largest:
#             second_largest = arr[i]
#         if arr[i] < smallest:
#             second_smallest = smallest
#             smallest = arr[i]
#         elif arr[i] < second_smallest and arr[i] != smallest:
#             second_smallest = arr[i]
#     return [second_largest,second_smallest]
# print(getSecondOrderElements(n,arr))                    
    
    
    

 
            
    
