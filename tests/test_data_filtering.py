from src.data_filtering import get_adult_user_names
def test_basic():
    users=[{'name':'A','age':20},{'name':'B','age':10}]
    assert get_adult_user_names(users)==['A']
