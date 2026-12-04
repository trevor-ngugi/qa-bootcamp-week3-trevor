import pytest
import requests
from conftest import cart

api = 'https://api.practicesoftwaretesting.com'

def test_create_cart():
    cart_id = None

    try:
        response = requests.post(
            f'{api}/carts',
            timeout=10
        )

        assert response.status_code == 201, (
            f"Expected 201, got {response.status_code}"
        )

        data = response.json()

        cart_id = data.get('id')

        assert isinstance(cart_id, str) and cart_id, (
            "Response should contain a non-empty string cart ID"
        )

    finally:
        if cart_id:
            cleanup = requests.delete(
                f'{api}/carts/{cart_id}',
                timeout=10
            )
            assert cleanup.status_code == 204


@pytest.mark.parametrize("quantity", [1, 2, 3])
def test_add_product_to_cart(cart, quantity):

    # Get an available product
    response = requests.get(
        f'{api}/products',
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()['data']
    assert products, "No products available for testing"

    product_id = products[0]['id']

    # Add product to cart
    add_response = requests.post(
        f'{api}/carts/{cart}',
        json={
            'product_id': product_id,
            'quantity': quantity
        },
        timeout=10
    )

    assert add_response.status_code == 200

    # Retrieve cart
    get_cart_response = requests.get(
        f'{api}/carts/{cart}',
        timeout=10
    )

    assert get_cart_response.status_code == 200

    cart_data = get_cart_response.json()

    # Find the product in the cart
    matching_items = [
        item for item in cart_data['cart_items']
        if item['product_id'] == product_id
    ]

    assert matching_items, (
        f"Product {product_id} was not found in the cart"
    )

    # Verify requested quantity
    assert matching_items[0]['quantity'] == quantity, (
        f"Expected quantity {quantity}, "
        f"got {matching_items[0]['quantity']}"
    )