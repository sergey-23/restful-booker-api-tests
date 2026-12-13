import pytest, requests
from tests.invalid_tokens import INVALID_TOKENS



@pytest.mark.parametrize('wrong_token', INVALID_TOKENS)
def test_DeleteBooking_auth_fail(base_url, booking, wrong_token):
    id, body = booking['bookingid'], booking['booking']

    response = requests.delete(
        f'{base_url}/booking/{id}',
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


