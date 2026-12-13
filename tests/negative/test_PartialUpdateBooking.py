import pytest, requests
from tests.invalid_tokens import INVALID_TOKENS



@pytest.mark.parametrize('wrong_token', INVALID_TOKENS)
def test_PartialUpdateBooking_auth_fail(base_url, booking, wrong_token):
    id, body = booking['bookingid'], booking['booking']

    response = requests.patch(
        f'{base_url}/booking/{id}',
        json={'firstname': 'AAA'},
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



def PartialUpdateBooking_wrong_get_bodies():

    bugs = {
        "bug 14":
        "Bug Report 14: PartialUpdateBooking accepts invalid values",

        "bug 15":
        "Bug Report 15: PartialUpdateBooking accepts invalid values for "
        "bookingdates",
    }

    bodies = [
        pytest.param(
            {
                "firstname": "MR.",
                "lastname": "Smith",
                "totalprice": 250,
                "depositpaid": "in process",
                "bookingdates": {
                    "checkin": "2026-11-18",
                    "checkout": "2026-11-21"
                },
                "additionalneeds": "discount on instant noodles"
            },
            marks=pytest.mark.xfail(reason=bugs["bug 14"])
        )
    ]

    cases = [

        # wrong value
        ("firstname", 33, "bug 14"),
        ("lastname", ["zxcv", "pp3"], "bug 14"),
        ("totalprice", -47, "bug 14"),
        ("depositpaid", "barely", "bug 14"),
        ("bookingdates", dict(), "bug 14"),
        ("additionalneeds", 4.44, "bug 14"),

        # null
        ("firstname", None, "bug 14"),
        ("lastname", None, "bug 14"),
        ("totalprice", None, "bug 14"),
        ("depositpaid", None, "bug 14"),
        ("bookingdates", None, "bug 14"),
        ("additionalneeds", None, "bug 14"),

        # additional checks for bookingdates value
        (
            "bookingdates",
            {"checkin": "yes", "checkout": "2026-11-29"},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkin": None, "checkout": "2026-11-29"},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkout": "2026-11-29"},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkin": "2026-12-25", "checkout": "05-01-2027"},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkin": "2026-12-25", "checkout": None},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkin": "2026-12-25"},
            "bug 15"
        ),
        (
            "bookingdates",
            {"checkin": "2027-12-25", "checkout": "2026-01-05"},
            "bug 15"
        )
    ]

    for field, value, bug in cases:

        # Create test body.

        body = {field: value}

        # Mark if needed.

        if bug:
            body = pytest.param(
                body, marks=pytest.mark.xfail(reason=bugs[bug])
            )

        bodies.append(body)

    return bodies



@pytest.mark.parametrize(
    'partial_changes', PartialUpdateBooking_wrong_get_bodies()
)
def test_PartialUpdateBooking_wrong(base_url, token, booking, partial_changes):
    id, body = booking["bookingid"], booking["booking"]

    response = requests.patch(
        f'{base_url}/booking/{id}',
        json=partial_changes,
        cookies={"token": token}
    )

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


