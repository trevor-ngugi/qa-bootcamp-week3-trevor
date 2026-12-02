import requests
r = requests.get('https://api.practicesoftwaretesting.com/products',timeout=10)
print("Status Code: " + str(r.status_code))
total=r.json()['total']
print("Total Products: " + str(total))
