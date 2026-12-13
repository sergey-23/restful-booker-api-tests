import pytest, requests



@pytest.fixture(scope='session')
def base_url():
    return 'https://restful-booker.herokuapp.com'



@pytest.fixture(scope='session')
def credentials():
    return {'username': 'admin', 'password': 'password123'}



@pytest.fixture(scope='module')
def token(base_url, credentials):
    response = requests.post(f'{base_url}/auth', json=credentials)
    return response.json()['token']



@pytest.fixture(scope='function')
def booking(base_url, token):

    body = {
        "firstname": "test_username",
        "lastname": "test_userlastname",
        "totalprice": 123,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-09",
            "checkout": "2026-11-20"
        },
    }

    response = requests.post(f'{base_url}/booking', json=body).json()

    yield response

    id = response['bookingid']
    requests.delete(f'{base_url}/booking/{id}', cookies={'token': token})


