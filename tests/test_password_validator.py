from src.password_validator import is_valid_password
def test_valid():
    assert is_valid_password("Abc12345")
