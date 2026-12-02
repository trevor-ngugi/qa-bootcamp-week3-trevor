import pytest
import requests

def test_get_products():
    response = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
    data = response.json()
    assert data['total'] >= 0, "Total products should be a non-negative integer"
    
def test_get_first_product_has_name():
    response = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
    product = response.json()
    assert product['data'][0]['name'], "First product should have a name"