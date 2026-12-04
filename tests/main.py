def getWeather(temp):
    if temp>30:
        return "Hot"
    else:
        return "Cold"

def add(a,b):
    return a+b

def divide(a,b):
    if b==0:
        raise ValueError("Cannot divide by zero")
    else:
        return a/b


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

