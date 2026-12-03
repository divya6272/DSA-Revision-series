# n = [3,4,5,5,7,8,2,5,14,14]
# m = [111,123,4,5,6,14,3,15]
# result = []

# Brute Force Solution-
# for num in m:
#     count = 0
#     for nums in n:
#         if num == nums:
#             count += 1
#     result.append(count)        
# print(result)  

# Time Complexity = O(n x m)
# Space Complexity = O(N) or O(1)

# Using the Hashing-
# Hashing prestored the values into some data structure like dict,list,set and then fetching it.
# n = [10,20,30,40,50,60,70,80]
# m = [20,30,90,100,110]
# hash_map = [0] * 81
# for i in n:
#     hash_map[i] += 1
# for j in m:
#     if j < 10 or j >80:
#         print(0,end="")
#     else:
#         print(hash_map[j],end="") 

# Doubt: If you want to print the number in one line you can use the (end="") in all the print function you wrote not in one.

# Same but now using the dictionary-

# n = [10,20,30,40,50,60,70,80]
# m = [20,30,90,100,110]

# freq_map = {}
# for i in n:
#     freq_map[i] = freq_map.get(i,0)+ 1
# for j in m:
#     if j < 10 or j > 80:
#         print(0,end="")
#     else:
#         print(freq_map[j],end="") 

# Time Complexity = O(n+m)
# Space Complexity for using the hashing- O(1) and for using the frequency map- O(N) ~ because we are using the extra space which is frequency_map.


       
       
    


      
    
    
