import requests
r = requests.get('https://api.practicesoftwaretesting.com/products',timeout=10)
print("Status Code: " + str(r.status_code))
total=r.json()['total']
print("Total Products: " + str(total))
print(r.json()['data'][0]['id'])

r=requests.post('https://api.practicesoftwaretesting.com/carts',timeout=10) 
cart_id=r.json()['id']
print("Cart ID: " + str(cart_id))

response = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
product = response.json()
product_id = product['data'][0]['id']
quantity = 1
add_response = requests.post(f'https://api.practicesoftwaretesting.com/carts/{cart_id}', json={'product_id': product_id, 'quantity': quantity}, timeout=10)
get_cart_response = requests.get(f'https://api.practicesoftwaretesting.com/carts/{cart_id}', timeout=10)

cart_data = get_cart_response.json()
print("Products in Cart: " + str(cart_data['cart_items'][0]['product_id']))