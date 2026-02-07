from src.password_validator import is_valid_password
def test_valid():
    assert is_valid_password("Abc12345")

def test_too_short():
    assert not is_valid_password("Ab1")

def test_missing_uppercase():
    assert not is_valid_password("abc12345")

def test_missing_lowercase():
    assert not is_valid_password("ABC12345")

def test_missing_digit():
    assert not is_valid_password("Abcdefgh")

def test_valid_with_special_characters():
    assert is_valid_password("Abc12345!")

def test_only_uppercase():
    assert not is_valid_password("ABCDEFGH")

def test_only_lowercase():
    assert not is_valid_password("abcdefgh")

def test_only_digits():
    assert not is_valid_password("12345678")
