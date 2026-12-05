# Problem: # https://www.geeksforgeeks.org/problems/print-1-to-n-without-using-loops3621/1
# class solution:
#     def printTillN(self,n):
#         if n == 0:
#             return # This is called base condition.
#         self.printTillN(n-1)
#         print(n,end=" ")

# VS solution-
# def printTillN(n):
#     if n == 0:
#         return    # returns the value back.
#     printTillN(n-1)
#     print(n, end=" ")  # print something.
# printTillN(5)  # print whatever the function returns.
