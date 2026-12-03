# s = "aabbccddeeffgghhkshddei"
# q = ["a","z","f","o"]

# hash_map = [0] * 26
# result = []

# for i in s:
#     ascii_value = ord(i)
#     index = ascii_value - 97
#     hash_map[index] += 1
# for j in q:
#     ascii_value = ord(j)
#     index = ascii_value - 97
#     result.append(hash_map[index])
# print(result,end="")    

# Time Complexity = O(s+q)
# Space Complexity = O(N) ~ Because you are using the extra space.

# s = "ABBCCJDUHEDJEDJEYUDHEJDDHYUGDDEKDEJDDU"
# q = ["A","H","J","D","K","E","U","G","B"]

# hash_map = [0] * 127
# for i in s:
#     ascii_value = ord(i)
#     index = ascii_value
#     hash_map[index] += 1
# for j in q:
#     ascii_value = ord(j)
#     index = ascii_value
#     print(hash_map[index],end="")    

# Time Complexity = O(s+q)
# Space Complexity = O(N) ~ Because you are using the extra space.

# ASCII Value -
# Convert the ascii value into characters & orders. chr() & ord()
# Lowercase ASCII Values- 97-122 and uppercase ASCII Values- 65-90


# If both the uppercase and lowercase in the variable.
# s = "AbCdEf"
# result = []
# for i in s:
#     ascii_value = ord(i)
#     if 65 <= ascii_value <= 90:
#         result.append("Uppercase")
#     elif 97 <= ascii_value <= 122:
#         result.append("Lowercase")
        
# print(result,end="")         
    
    


    
    
    
