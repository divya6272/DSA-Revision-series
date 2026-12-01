# nums = [5,6,7,7,1,344,5,5,56]
# freq_map = {} # / dict()
# for n in nums: # for i in range(0, len(nums))
#     if n in freq_map: # if nums[i] in freq_map:
#         freq_map[n] += 1 # freq_map[nums[i]] += 1
#     else:
#         freq_map[n] = 1 # freq_map[nums[i]] = 1
# print(freq_map[344])    

# Time Complexity = O(N) ~ Because in the dictionary finding the element, stores the element, delete the element all are complete in the O(1) operation on average case.
# Space Complexity = O(N) ~ We use the dictionary.

# Using the .get() - Function
# nums = [3,4,5,6,7,8,7,9]
# hash_map = dict()
# for i in range(0,len(nums)):
#     hash_map[nums[i]] = hash_map.get(nums[i],0)+1 # Dry run of how the .get() is work- hash_map[nums[4]] = hash_map.get(7),0 = if 7 are not there they write the 0 value in the 7. Just like this- 7:0 and after that they add the 1 = 0+1 = 1 and now the updated dictionary looks like this- 7:1. 
# print(hash_map[9]) 

# Time Complexity = O(N) ~ Because in the dictionary finding the element, stores the element, delete the element all are complete in the O(1) operation on average case.
# Space Complexity = O(N) ~ We use the dictionary.         

