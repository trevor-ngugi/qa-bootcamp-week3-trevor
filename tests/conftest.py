import pytest
import requests
import sqlite3

api='https://api.practicesoftwaretesting.com'

@pytest.fixture
def cart():
    r=requests.post(f'{api}/carts',timeout=10) 
    cart_id=r.json()['id']
    yield cart_id
    requests.delete(f'{api}/carts/{cart_id}',timeout=10)


@pytest.fixture
def db():
    # Setup code for the database fixture
    db_connection = sqlite3.connect('data/shop.db')
    yield db_connection
    # Teardown code for the database fixture
    db_connection.close() 
