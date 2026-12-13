import pytest, requests



@pytest.mark.parametrize('id', [None, 'a', '-1', 'b3', True])
def test_GetBooking_wrong(base_url, id):

    response = requests.get(f'{base_url}/booking/{id}')

    assert response.status_code == 404, (
        f'Expected 404 but got {response.status_code}'
    )
    assert response.text == 'Not Found', (
        f'Expected Not Found but got {response.text}'
    )



@pytest.mark.xfail(reason='Bug Report 2: GetBooking Accepts an Invalid ID')
@pytest.mark.parametrize('trail', ['abcd', '.75'])
def test_GetBooking_id_bug(base_url, booking, trail):
    id, body = booking['bookingid'], booking['booking']

    wrong_id = f'{id}{trail}'
    response = requests.get(f'{base_url}/booking/{wrong_id}')

    assert response.status_code == 404, (
        f'Expected 404 but got {response.status_code}'
    )
    assert response.text == 'Not Found', (
        f'Expected Not Found but got {response.text}'
    )


