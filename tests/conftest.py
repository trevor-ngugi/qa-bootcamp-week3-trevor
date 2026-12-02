import pytest
import requests

api='https://api.practicesoftwaretesting.com'

@pytest.fixture
def cart():
    r=requests.post(f'{api}/carts',timeout=10) 
    cart_id=r.json()['id']
    yield cart_id
    requests.delete(f'{api}/carts/{cart_id}',timeout=10)

# use above in the  file
# 
