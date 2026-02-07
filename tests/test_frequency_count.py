from src.frequency_count import most_frequent
def test_freq():
    assert most_frequent([1, 2, 1, 3, 1]) == 1
    assert most_frequent([1, 1, 2, 2, 3]) == 1  # 1 and 2 both appear twice, but 1 is the first
    assert most_frequent([3, 3, 3, 2, 2, 1]) == 3  # 3 appears most frequently
    assert most_frequent([5, 5, 5, 5, 5]) == 5  # Only one number
    assert most_frequent([]) is None  # Edge case: empty list
    assert most_frequent([1, 2, 3, 4, 5]) == 1  # All unique, returns first
