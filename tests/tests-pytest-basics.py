from main import getWeather, add, divide,is_prime
import pytest
@pytest.mark.parametrize("num, expected", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),          
    (16, False),
    (17, True),
    (18, False),
    (19, True),
    (20, False),
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected


def test_getWeather():
    assert getWeather(35)=="Hot"

def test_add():
    assert add(2, 3) == 5 ,"2 + 3 should equal 5"
    assert add(-1, 1) == 0 ,"(-1) + 1 should equal 0"
    assert add(0, 0) == 0 ,"0 + 0 should equal 0"

def test_divide():
    with pytest.raises(ValueError , match="Cannot divide by zero"):
        divide(10, 0)

