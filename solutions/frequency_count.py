def most_frequent(nums):
    from collections import Counter
    return Counter(nums).most_common(1)[0][0] if nums else None
