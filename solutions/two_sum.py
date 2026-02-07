# ####### Constraints

# You cannot use the same element twice

# ####### Follow-ups

# Ask progressively:

# Naive solution?

# Can we do better than O(n²)?

# What extra memory is required?

# ####### What this tests

# Algorithm optimization

# Set/dict usage

# Ability to improve code iteratively

# ####### Good signals

# Starts with brute force, then optimizes

# Uses a set or dict

# Explains time vs space tradeoff

# ####### Red flags

# Jumps to solution without understanding

# Uses sorting but can’t justify it

# Breaks on duplicates

def has_two_sum(nums,target):
    seen=set()
    for n in nums:
        if target-n in seen: return True
        seen.add(n)
    return False
