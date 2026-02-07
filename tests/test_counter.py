from src.counter import Counter
def test_counter():
    c=Counter(); c.increment()
    assert c.get_value()==1
