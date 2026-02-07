from src.counter import Counter
def test_counter():
    c = Counter()
    c.increment()
    assert c.get_value() == 1

    c.increment()
    assert c.get_value() == 2

    c.decrement()
    assert c.get_value() == 1

    c.decrement()
    assert c.get_value() == 0

    c.decrement()  # Should not go below zero
    assert c.get_value() == 0

    c.increment()
    assert c.get_value() == 1
