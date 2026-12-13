import pytest, requests
from jsonschema import validate
from schemas.booking_schemas import (
    GetBookingIds_response_schema,
    GetBooking_response_schema,
    CreateBooking_response_schema,
)



FULL_CHANGES = [
    {
        "firstname": "testname", # only required fields
        "lastname": "testlastname",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-10-01",
            "checkout": "2026-10-15"
        },
    },
    {
        "firstname": "asdf", # additional field
        "lastname": "qwer",
        "totalprice": 222,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-11-09",
            "checkout": "2026-11-27"
        },
        "additionalneeds": "The One ring"
    }
]



CHANGES = [
    {
        'totalprice': 861,
        'bookingdates': {
            'checkin': '2026-12-02',
            'checkout': '2026-12-05'
        }
    },
    {
        'depositpaid': False,
        'additionalneeds': 'coffee'
    },
]



def test_GetBookingIds(base_url):

    response = requests.get(f'{base_url}/booking')

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    assert len(data) > 0, 'Booking list is empty'
    validate(data, GetBookingIds_response_schema)



@pytest.mark.parametrize('body', FULL_CHANGES)
def test_CreateBooking(base_url, body):

    # Create booking.

    response = requests.post(f'{base_url}/booking', json=body)

    # Check response.

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    assert data['booking'] == body, (
        f"Expected {body} but got {data['booking']}"
    )
    validate(data, CreateBooking_response_schema)

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    id = data['bookingid']
    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)



def test_DeleteBooking(base_url, token):

    # Create booking.

    body = {
        "firstname": "The dark lord",
        "lastname": "unknown",
        "totalprice": 99,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-02",
            "checkout": "2026-11-09"
        },
        "additionalneeds": "one little hobbit"
    }

    response = requests.post(f'{base_url}/booking', json=body)
    id = response.json()['bookingid']

    # Delete the booking.

    response = requests.delete(
        f'{base_url}/booking/{id}',
        cookies={'token': token}
    )

    # Check response.

    assert response.status_code == 201, (
        f'Expected 201 but got {response.status_code}'
    )
    assert response.text == 'Created', (
        f'Expected Created but got {response.text}'
    )

    # Check deletion. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    assert response.status_code == 404, (
        f'Expected 404 but got {response.status_code}'
    )
    assert response.text == 'Not Found', (
        f'Expected Not Found but got {response.text}'
    )



def test_GetBooking(base_url, booking):
    id, body = booking['bookingid'], booking['booking']

    # Get the booking.

    response = requests.get(f'{base_url}/booking/{id}')

    # Check response.

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)



@pytest.mark.parametrize('changes', CHANGES)
def test_UpdateBooking(base_url, token, booking, changes):
    id, body = booking['bookingid'], booking['booking']

    # Change the booking.

    body.update(changes)
    response = requests.put(
        f'{base_url}/booking/{id}',
        json=body,
        cookies={'token': token}
    )

    # Check response.

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)



@pytest.mark.parametrize('partial_changes', CHANGES)
def test_PartialUpdateBooking(base_url, token, booking, partial_changes):
    id, body = booking['bookingid'], booking['booking']

    # Change the booking.

    response = requests.patch(
        f'{base_url}/booking/{id}',
        json=partial_changes,
        cookies={'token': token}
    )

    # Check response.

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    body.update(partial_changes)
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"
    validate(data, GetBooking_response_schema)


