# ############ Follow-ups

# What is the time complexity?

# How would you handle very large input?

# ############ What this tests

# Hash maps (dict)

# Iteration

# Basic complexity reasoning

# ############ Good solutions

# Uses a dictionary to count occurrences

# Single pass or two simple passes

# ############ Red flags

# Nested loops (O(n²)) without noticing

# Sorting unnecessarily

# Can’t explain why dict is used

def most_frequent(nums):
    from collections import Counter
    return Counter(nums).most_common(1)[0][0] if nums else None

def most_frequent_hashmap(nums):
    if not nums:
        return None
    
    freq_map = {}
    for num in nums:
        freq_map[num] = freq_map.get(num, 0) + 1
    
    return max(freq_map, key=freq_map.get)

def most_frequent_bruteforce(nums):
    if not nums:
        return None
    
    max_count = 0
    max_num = None
    
    for num in nums:
        count = sum(1 for x in nums if x == num)
        if count > max_count:
            max_count = count
            max_num = num
    
    return max_num