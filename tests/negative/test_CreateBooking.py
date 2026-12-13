import pytest, requests



def CreateBooking_wrong_get_bodies():

    bugs = {

        "bug 3":
        "Bug Report 3: Incorrect HTTP Status Code on CreateBooking Failure",

        "bug 4":
        "Bug Report 4: CreateBooking accepts totalprice field with a string",

        "bug 5":
        "Bug Report 5: CreateBooking accepts depositpaid field with a number",

        "bug 6":
        "Bug Report 6: CreateBooking accepts invalid value for additionalneeds",

        "bug 7":
        "Bug Report 7: CreateBooking accepts invalid values for bookingdates",
    }

    default_bug = "bug 3"

    mark = pytest.mark.xfail(reason=bugs[default_bug])

    invalid_bodies = [
        pytest.param(None, marks=mark),
        pytest.param(dict(), marks=mark),
        pytest.param(dict(zip('123', 'abc')), marks=mark),
        pytest.param(
            {
                "firstname": "Name",
                "extrafield": "some value"
            },
            marks=mark
        )
    ]

    valid_body = {
        "firstname": "some-name",
        "lastname": "some-lastname",
        "totalprice": 765,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-11-12",
            "checkout": "2026-11-29"
        },
    }

    cases = (

        # wrong value
        ("firstname", 123, None),
        ("lastname", 456.78, None),
        ("totalprice", "123", "bug 4"),
        ("depositpaid", 123, "bug 5"),
        ("bookingdates", 77, None),
        ("additionalneeds", False, "bug 6"),

        # null
        ("firstname", None, None),
        ("lastname", None, None),
        ("totalprice", None, None),
        ("depositpaid", None, None),
        ("bookingdates", None, None),
        ("additionalneeds", None, "bug 6"),

        # missing mandatory field
        ("firstname", "del", None),
        ("lastname", "del", None),
        ("totalprice", "del", None),
        ("depositpaid", "del", None),
        ("bookingdates", "del", None),

        # additional checks for bookingdates value
        (
            "bookingdates",
            {"checkin": False, "checkout": "2026-11-29"},
            "bug 7"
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
            {"checkin": "2026-11-12", "checkout": "fine"},
            "bug 7"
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
            {"checkin": "2026-11-17", "checkout": "2026-11-03"},
            "bug 7"
        ),
        (
            "bookingdates",
            dict(),
            None
        ),
        (
            "bookingdates",
            {"key": "value"},
            None
        ),
    )

    for field, wrong_value, bug in cases:

        # create body
        body = valid_body.copy()
        if wrong_value == "del":
            del body[field]
        else:
            body[field] = wrong_value

        # mark if needed
        if bug:
            body = pytest.param(
                body, marks=pytest.mark.xfail(reason=bugs[bug])
            )
        elif default_bug:
            body = pytest.param(body, marks=mark)

        invalid_bodies.append(body)

    return invalid_bodies



@pytest.mark.parametrize('body', CreateBooking_wrong_get_bodies())
def test_CreateBooking_wrong(base_url, body):

    response = requests.post(f'{base_url}/booking', json=body)

    assert response.status_code == 400, (
        f'Expected 400 but got {response.status_code}'
    )
    assert response.text == 'Bad Request', (
        f'Expected Bad Request but got {response.text}'
    )

    # TODO: check the database to confirm that the booking wasn't created


