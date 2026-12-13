import pytest, requests
from tests.invalid_tokens import INVALID_TOKENS



@pytest.mark.parametrize('wrong_token', INVALID_TOKENS)
def test_UpdateBooking_auth_fail(base_url, booking, wrong_token):
    id, body = booking['bookingid'], booking['booking']

    new_body = {
        "firstname": "gfdsa",
        "lastname": "gfdsA",
        "totalprice": 323,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-05",
            "checkout": "2026-11-09"
        },
    }

    response = requests.put(
        f'{base_url}/booking/{id}',
        json=new_body,
        cookies={'token': wrong_token}
    )

    # Check response.

    assert response.status_code == 403, (
        f'Expected 403 but got {response.status_code}'
    )
    assert response.text == 'Forbidden', (
        f'Expected Forbidden but got {response.text}'
    )

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    data = requests.get(f'{base_url}/booking/{id}').json()
    assert data == body, f'Expected {body} but got {data}'



def UpdateBooking_wrong_get_bodies():

    bugs = {
        "bug 9":
        "Bug Report 9: Incorrect HTTP Status Code on UpdateBooking Failure",

        "bug 10":
        "Bug Report 10: UpdateBooking accepts invalid value for totalprice",

        "bug 11":
        "Bug Report 11: UpdateBooking accepts invalid value for depositpaid",

        "bug 12":
        "Bug Report 12: UpdateBooking accepts invalid value for additionalneeds",

        "bug 13":
        "Bug Report 13: UpdateBooking accepts invalid values for bookingdates"
    }

    bodies = [
        None,
        dict(),
        dict(zip('abc', '123')),
        {
            "totalprice": 231,
            "extrafield": "some value"
        }
    ]

    valid_body = {
        "firstname": "NAME",
        "lastname": "LASTNAME",
        "totalprice": 889,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-11-16",
            "checkout": "2026-12-16"
        },
    }

    cases = [

        # wrong value
        ("firstname", True, "bug 9"),
        ("lastname", -70, "bug 9"),
        ("totalprice", [1,2,3], "bug 10"),
        ("depositpaid", "indeed", "bug 11"),
        ("bookingdates", "asdfgh", None),
        ("additionalneeds", 444, "bug 12"),

        # null
        ("firstname", None, None),
        ("lastname", None, None),
        ("totalprice", None, None),
        ("depositpaid", None, None),
        ("bookingdates", None, None),
        ("additionalneeds", None, "bug 12"),

        # missing required field
        ("firstname", "del", None),
        ("lastname", "del", None),
        ("totalprice", "del", None),
        ("depositpaid", "del", None),
        ("bookingdates", "del", None),

        # additional checks for bookingdates value
        (
            "bookingdates",
            {"checkin": "morning", "checkout": "2026-11-29"},
            "bug 13"
        ),
        (
            "bookingdates",
            {"checkin": None, "checkout": "2026-11-29"},
            None
        ),
        (
            "bookingdates",
            {"checkout": "2026-11-29"},
            None
        ),
        (
            "bookingdates",
            {"checkin": "2026-11-12", "checkout": "01-12-2026"},
            "bug 13"
        ),
        (
            "bookingdates",
            {"checkin": "2026-11-12", "checkout": None},
            None
        ),
        (
            "bookingdates",
            {"checkin": "2026-11-12"},
            None
        ),
        (
            "bookingdates",
            {"checkin": "2027-11-16", "checkout": "2026-11-25"},
            "bug 13"
        )
    ]

    for field, value, bug in cases:

        # Create test body.

        body = valid_body.copy()
        if value == 'del':
            del body[field]
        else:
            body[field] = value

        # Mark if needed.

        if bug:
            body = pytest.param(
                body, marks=pytest.mark.xfail(reason=bugs[bug])
            )

        bodies.append(body)

    return bodies



@pytest.mark.parametrize('new_body', UpdateBooking_wrong_get_bodies())
def test_UpdateBooking_wrong(base_url, token, booking, new_body):
    id, body = booking['bookingid'], booking['booking']

    # Change booking.

    response = requests.put(
        f'{base_url}/booking/{id}',
        json=new_body,
        cookies={'token': token}
    )

    # Check response.

    assert response.status_code == 400, (
        f'Expected 400 but got {response.status_code}'
    )
    assert response.text == 'Bad Request', (
        f'Expected Bad Request but got {response.text}'
    )

    # Check the booking. Since we don't have access to the database,
    # we are going to use the GET endpoint instead.

    response = requests.get(f'{base_url}/booking/{id}')

    data = response.json()
    assert data == body, f"Expected {body} but got {data}"


