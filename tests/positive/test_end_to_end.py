import requests
from jsonschema import validate
from schemas.booking_schemas import (
    GetBooking_response_schema,
    CreateBooking_response_schema,
)



def test_end_to_end(base_url, token):

    # Create booking ==========================================================

    body = {
        "firstname": "user_name",
        "lastname": "user_lastname",
        "totalprice": 399,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-04",
            "checkout": "2026-11-09"
        },
        "additionalneeds": "cup of tea"
    }

    response = requests.post(f'{base_url}/booking', json=body)

    # Check response.

    assert response.status_code == 200, (
        f'Create booking stage expected 200 but got {response.status_code}'
    )

    data = response.json()
    validate(data, CreateBooking_response_schema)
    assert data['booking'] == body, (
        f"Create booking stage expected {body} but got {data['booking']}"
    )

    # Get booking =============================================================

    id = data['bookingid']
    response = requests.get(f'{base_url}/booking/{id}')

    # Check response.

    assert response.status_code == 200, (
        f'Get booking stage expected 200 but got {response.status_code}'
    )

    data = response.json()
    validate(data, GetBooking_response_schema)
    assert data == body, (
        f"Get booking stage expected {body} but got {data}"
    )

    # Change booking ==========================================================

    partial_change = {
        "firstname": "name_user",
        "lastname": "lastname_user"
    }

    response = requests.patch(
        f'{base_url}/booking/{id}',
        json=partial_change,
        cookies={'token': token}
    )

    body.update(partial_change)

    # Check repsonse.

    assert response.status_code == 200, (
        f'Change booking stage expected 200 but got {response.status_code}'
    )

    data = response.json()
    validate(data, GetBooking_response_schema)
    assert data == body, (
        f"Change booking stage expected {body} but got {data}"
    )

    # Check changes ===========================================================

    # Since we don't have access to the database, we are going to use the GET
    # endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')
    data = response.json()
    assert data == body, (
        f"Check changes stage expected {body} but got {data}"
    )

    # Delete booking ==========================================================

    response = requests.delete(
        f'{base_url}/booking/{id}',
        cookies={'token': token}
    )

    # Check response.

    assert response.status_code == 201, (
        f'Delete booking stage expected 201 but got {response.status_code}'
    )
    assert response.text == 'Created', (
        f'Delete booking stage expected Created but got {response.text}'
    )

    # Check deletion ==========================================================

    response = requests.get(f'{base_url}/booking/{id}')

    # Check response.

    assert response.status_code == 404, (
        f'Check deletion stage expected 404 but got {response.status_code}'
    )
    assert response.text == 'Not Found', (
        f'Check deletion stage expected Not Found but got {response.text}'
    )


