# Recursion- When the function call itself.
# If the function call inside the function they will through the infinite recursion problem, which known as StackOverflow error but this are the generic name for the languages- C++,Java.In Python we will call this 987 Recursion.
# StackOverflow means- Whenever the function call they have store/saved the calling function in there stack.

# Print the divya N times- (Head Recursion)
# count = 0
# def names():
#     global count
#     if count == 8:
#         return
#     print("Divya")
#     count += 1
#     names()
# names()    

#Print the divya N times- (Tail Recursion)
# count = 0
# def name():
#     global count
#     if count == 10:
#         return
#     count += 1
#     name()
#     print("Divya")
# name()    
    
# Only Know this things- Head Recursion- 1st job is call. Then function. Tail Recursion- 1st function is call. Then job.
# Time Complexity = O(N)
# Space Complexity = O(1)
# Recusion tree is must to draw to see how the flow is going to call one by one. 
# Head Recursion and Tail Recursion Tree are in the images folder inside the Recursion.
# UnboundLocalError occurs- When you don't write the "global count" line in the code because python treat the count as a local variable and you need to access the local count before it is accessing the value.


    
   
