import pytest
from profile_validator import isNotified

@pytest.mark.parametrize("user, expected", [
    ({"id": 1, "username": "John", "settings": {"notifications": True}}, True),
    ({"id": 2, "username": "Jane"}, False),
    ({"id": 3, "username": "Bob", "settings": {"notifications": False}}, False),
    ({}, False)
])
def test_isNotified(user, expected):
    assert isNotified(user) == expected

def test_isNotified_with_missing_settings():
    user = {"id": 4, "username": "Alice"}
    assert isNotified(user) == False    

def test_isNotified_with_settings():
    user = {"id": 5, "username": "Charlie", "settings": {"notifications": True}}
    assert isNotified(user) == True

def test_isNotified_with_settings_false():
    user = {"id": 6, "username": "David", "settings": {"notifications": False}}
    assert isNotified(user) == False

def test_isNotified_with_empty_dict():
    user = {}
    assert isNotified(user) == False    
