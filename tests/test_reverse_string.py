import pytest
from reverse_string import reverse_string

def test_basic():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"

def test_empty_string():
    assert reverse_string("") == ""

def test_single_char():
    assert reverse_string("A") == "A"

def test_palindrome():
    assert reverse_string("madam") == "madam"
