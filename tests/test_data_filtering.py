from src.data_filtering import get_adult_user_names
def test_basic():
    users = [{'name': 'A', 'age': 20}, {'name': 'B', 'age': 10}]
    assert get_adult_user_names(users) == ['A']

def test_multiple_adults():
    users = [{'name': 'A', 'age': 20}, {'name': 'B', 'age': 25}, {'name': 'C', 'age': 17}]
    assert get_adult_user_names(users) == ['A', 'B']

def test_no_adults():
    users = [{'name': 'A', 'age': 15}, {'name': 'B', 'age': 10}]
    assert get_adult_user_names(users) == []

def test_empty_list():
    users = []
    assert get_adult_user_names(users) == []

def test_sorted_output():
    users = [{'name': 'C', 'age': 30}, {'name': 'A', 'age': 20}, {'name': 'B', 'age': 25}]
    assert get_adult_user_names(users) == ['A', 'B', 'C']
