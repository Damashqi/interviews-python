from src.two_sum import has_two_sum
def test_two_sum():
    assert has_two_sum([2, 7, 11], 9)
    assert has_two_sum([1, 2, 3, 4, 5], 9)
    assert not has_two_sum([1, 2, 3], 10)
    assert has_two_sum([0, 0, 1], 0)
    assert not has_two_sum([5], 10)
    assert not has_two_sum([], 5)
    assert has_two_sum([-1, 5, 3], 2)
    assert not has_two_sum([1, 1, 1], 3)
    assert has_two_sum([1, 2, 3, 6], 8)
