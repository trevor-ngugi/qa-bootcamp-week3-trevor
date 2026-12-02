import pytest
import requests
from conftest import cart

def test_add_product_to_cart(cart):
    response = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
    product = response.json()
    product_id = product['data'][0]['id']
    quantity = 1
    add_response = requests.post(f'https://api.practicesoftwaretesting.com/carts/{cart}', json={'product_id': product_id, 'quantity': quantity}, timeout=10)
    assert add_response.status_code == 200, f"Expected status code 200, but got {add_response.status_code}"
    get_cart_response = requests.get(f'https://api.practicesoftwaretesting.com/carts/{cart}', timeout=10)
    assert get_cart_response.status_code == 200, f"Expected status code 200, but got {get_cart_response.status_code}"
    cart_data = get_cart_response.json()
    products_in_cart = cart_data['cart_items'][0]['product_id']
    assert products_in_cart == product_id, f"Expected product ID {product_id} in cart, but got {products_in_cart}"

def test_missing_quantity(cart):
    response = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
    product = response.json()
    product_id = product['data'][0]['id']

    add_response = requests.post(f'https://api.practicesoftwaretesting.com/carts/{cart}',headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }, json={'product_id': product_id}, timeout=10)
    cart_check = requests.get(f'https://api.practicesoftwaretesting.com/carts/{cart}',timeout=10)
    assert add_response.status_code == 422, f"Expected status code 422 for missing quantity, but got {add_response.status_code}"

