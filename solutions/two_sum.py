def has_two_sum(nums,target):
    seen=set()
    for n in nums:
        if target-n in seen: return True
        seen.add(n)
    return False
