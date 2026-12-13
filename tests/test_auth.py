import pytest, requests



def test_CreateToken(base_url, credentials):

    response = requests.post(f'{base_url}/auth', json=credentials)

    assert response.status_code == 200, (
        f'Expected 200 but got {response.status_code}'
    )

    data = response.json()
    assert 'token' in data, 'token not in response'
    assert isinstance(data['token'], str), 'token not a string'



@pytest.mark.xfail(
    reason='Bug Report 1: Incorrect HTTP Status Code on Authentication Failure'
)
@pytest.mark.parametrize(
    'invalid_credentials',
    [
        None,                                         # request without body
        dict(),
        {'username': 'qqwer', 'password': 'pword'},
        {'username': 'admin', 'password': 'pword'},       # correct username
        {'username': 'admin', 'password': ''},
        {'username': 'admin'},
        {'username': 'qqwer', 'password': 'password123'}, # correct password
        {'username': '', 'password': 'password123'},
        {'password': 'password123'},
    ]
)
def test_CreateToken_wrong(base_url, invalid_credentials):

    response = requests.post(f'{base_url}/auth', json=invalid_credentials)

    data = response.json()
    assert 'token' not in data, (
        f'Got token {data['token']} with credentials {invalid_credentials}'
    )
    assert data['reason'] == 'Bad credentials', (
        f'Expected Bad credentials but got {data['reason']}'
    )

    # Status code check goes last because it's more important to verify that
    # the response doesn't contain a token.
    assert response.status_code == 401, (
        f'Expected 401 but got {response.status_code}'
    )


