import pytest, requests



BUG_TOTALPRICE_FLOAT = pytest.mark.xfail(
    reason='Bug Report 8: API truncates decimal part of totalprice field value'
)



@BUG_TOTALPRICE_FLOAT
def test_CreateBooking_totalprice_float(base_url, token):

    body = {
        "firstname": "Create",
        "lastname": "Booking",
        "totalprice": 123.45,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-15",
            "checkout": "2026-11-20"
        },
    }

    response = requests.post(f'{base_url}/booking', json=body)

    data = response.json()
    id = data['bookingid']
    value = data['booking']['totalprice']
    assert value == body['totalprice'], (
        f'Expected {body['totalprice']} but got {value}'
    )

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data['totalprice'] == body['totalprice'], (
        f'Expected {body['totalprice']} but got {data['totalprice']}'
    )

    # Delete booking after test.

    requests.delete(f'{base_url}/booking/{id}', cookies={'token': token})



@BUG_TOTALPRICE_FLOAT
def test_UpdateBooking_totalprice_float(base_url, token, booking):
    id, body = booking['bookingid'], booking['booking']

    body['firstname'] = "Update"
    body['totalprice'] = 321.54

    response = requests.put(
        f'{base_url}/booking/{id}',
        json=body,
        cookies={'token': token}
    )

    data = response.json()
    assert data['totalprice'] == body['totalprice'], (
        f'Expected {body['totalprice']} but got {data['totalprice']}'
    )

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data['totalprice'] == body['totalprice'], (
        f'Expected {body['totalprice']} but got {data['totalprice']}'
    )



@BUG_TOTALPRICE_FLOAT
def test_PartialUpdateBooking_totalprice_float(base_url, token, booking):
    id, body = booking['bookingid'], booking['booking']

    partial_change = {'firstname': 'PartialUpdate','totalprice': 22.33}

    response = requests.patch(
        f'{base_url}/booking/{id}',
        json=partial_change,
        cookies={'token': token}
    )

    data = response.json()
    assert data['totalprice'] == partial_change['totalprice'], (
        f'Expected {partial_change['totalprice']} but got {data['totalprice']}'
    )

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data['totalprice'] == partial_change['totalprice'], (
        f'Expected {partial_change['totalprice']} but got {data['totalprice']}'
    )


