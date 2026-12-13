# Bug Reports: Restful-Booker API

## Environment
* **API URL:** `https://restful-booker.herokuapp.com`
* **API Documentation:** [Restful-Booker Docs](https://restful-booker.herokuapp.com/apidoc/index.html)

## Bug Report 1: Incorrect HTTP Status Code on Authentication Failure

### Summary
The **POST `/auth`** endpoint (CreateToken) returns an HTTP `200` status code
instead of `401` when provided with invalid or missing credentials.

### Steps to Reproduce
1. Send a `POST` request to the `/auth` endpoint.
2. Provide an invalid username or password in the JSON payload.

### Expected Result
The server should reject the request with an **HTTP `401 Unauthorized`**
status code, indicating that authentication failed due to invalid credentials.

### Actual Result
The server returns an **HTTP `200 OK`** status code with an error message in
the response body.

**Response Body:**
```json
{
    "reason": "Bad credentials"
}
```

---

## Bug Report 2: GetBooking Accepts an Invalid ID

### Summary
The **GET `/booking/{ID}`** endpoint (GetBooking) implicitly converts
an invalid ID (for example: `123abcd`, `123.75`) to a number (`123`).

### Preconditions

A booking with `ID = 123` exists in the database.

### Steps to Reproduce
1. Send a **GET** request to `/booking/123abcd`
2. Send a **GET** request to `/booking/123.75`

### Expected Result
The server should reject the request with an **HTTP `404 Not Found`** status
code, indicating that the booking with the requested ID is not found.

### Actual Result
The server strips the trailing non-numeric characters and returns an
**HTTP `200 OK`** status code with the actual booking data.

---

## Bug Report 3: Incorrect HTTP Status Code on CreateBooking Failure

### Summary
The **POST `/booking`** endpoint (CreateBooking) returns an HTTP `500` status
code instead of `400` when provided with missing required field or invalid
data types in the JSON payload.

### Steps to Reproduce
1. Send a `POST` request to the `/booking` endpoint.
2. Provide a JSON payload missing mandatory fields (e.g., `firstname`,
`lastname`, `totalprice`, `depositpaid`, `bookingdates`):
```json
{
    "firstname": "user"
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server returns an **HTTP `500 Internal Server Error`** status code.

---

## Bug Report 4: CreateBooking accepts totalprice field with a string

### Summary
The **POST `/booking`** endpoint (CreateBooking) accepts JSON payload with
a string as the `totalprice` field value, responding with **HTTP `200 OK`**
status code instead of **HTTP `400 Bad Request`**.

### Steps to Reproduce
1. Send a `POST` request to the `/booking` endpoint.
2. Provide JSON payload with `totalprice` field containing a string.
For example:
```json
{
    "firstname": "some-name",
    "lastname": "some-lastname",
    "totalprice": "123",
    "depositpaid": true,
    "bookingdates": {
        "checkin": "2026-11-12",
        "checkout": "2026-11-29"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server returns an **HTTP `200 OK`** status code, indicating that
the booking was successfully created.

---

## Bug Report 5: CreateBooking accepts depositpaid field with a number

### Summary
The **POST `/booking`** endpoint (CreateBooking) accepts JSON payload with
a number as the `depositpaid` field value, responding with **HTTP `200 OK`**
status code instead of **HTTP `400 Bad Request`**.

### Steps to Reproduce
1. Send a `POST` request to the `/booking` endpoint.
2. Provide JSON payload with `depositpaid` field containing an invalid value.
For example:
```json
{
    "firstname": "some-name",
    "lastname": "some-lastname",
    "totalprice": 765,
    "depositpaid": 123,
    "bookingdates": {
        "checkin": "2026-11-12",
        "checkout": "2026-11-29"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server does not strictly validate the field data type, implicitly converts
it to `true`, and returns an **HTTP `200 OK`** status code, indicating that
the booking was successfully created.

---

## Bug Report 6: CreateBooking accepts invalid value for additionalneeds

### Summary
The **POST `/booking`** endpoint (CreateBooking) accepts a JSON payload with
an invalid value (for example: `false`, `null`) for the `additionalneeds`
field, responding with **HTTP `200 OK`** status code instead of
**HTTP `400 Bad Request`**.

### Steps to Reproduce
1. Send a `POST` request to the `/booking` endpoint.
2. Provide a JSON payload with `additionalneeds` field containing an invalid
value. For example:
```json
{
    "firstname": "some-name",
    "lastname": "some-lastname",
    "totalprice": 765,
    "depositpaid": true,
    "bookingdates": {
        "checkin": "2026-11-12",
        "checkout": "2026-11-29"
    },
    "additionalneeds": false
}
```
4. Send a `GET` request to the `/booking/{ID}` endpoint to inspect the created
booking data.

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server doesn't validate the field data type and returns an
**HTTP `200 OK`** status code, indicating that the booking was successfully
created. A subsequent **GET `/booking/{ID}`** request confirms that the server
explicitly saved and returned `"additionalneeds": null` instead of rejecting
the non-string value.


---

## Bug Report 7: CreateBooking accepts invalid values for bookingdates

### Summary
The **POST `/booking`** endpoint (CreateBooking) accepts a JSON payload where
the `bookingdates` subfields contain invalid data types, malformed dates or
a reversed date range, responding with **HTTP `200 OK`** instead of
**HTTP `400 Bad Request`**. For example:

1. invalid data type for `checkin`:
`{"checkin": false, "checkout": "2026-11-29"}`
2. invalid date format for `checkout`:
`{"checkin": "2026-11-12", "checkout": "fine"}`
3. `checkin` date is later than `checkout`:
`{"checkin": "2026-11-17", "checkout": "2026-11-03"}`

### Steps to Reproduce
1. Send a `POST` request to the `/booking` endpoint.
2. Provide a JSON payload where `bookingdates` field contains an invalid
value. For example:
```json
{
    "firstname": "some-name",
    "lastname": "some-lastname",
    "totalprice": 765,
    "depositpaid": true,
    "bookingdates": {
        "checkin": false,
        "checkout": "2026-11-29"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server only checks that the `checkin` and `checkout` keys are present
inside `bookingdates` without validating their values or logic, and returns
an **HTTP `200 OK`** status code, creating the booking.

---

## Bug Report 8: API truncates decimal part of totalprice field value

### Summary
Endpoints **POST `/booking`**, **PUT `/booking/{ID}`** and
**PATCH `/booking/{ID}`** truncate the decimal part of the `totalprice` field
value, storing and returning only the integer part.

### Steps to Reproduce
1. Send request to **POST `/booking`**, **PUT `/booking/{ID}`** or
**PATCH `/booking/{ID}`** (with valid authorization headers for `PUT` or
`PATCH`).

2. Provide a JSON body with a non-integer `totalprice` value. For example:
```json
{
    "firstname": "tst1",
    "lastname": "tst2",
    "totalprice": 22.33,
    "depositpaid": true,
    "bookingdates": {
        "checkin": "2026-11-15",
        "checkout": "2026-11-20"
    }
}
```
(for `PATCH`, sending `{"totalprice": 22.33}` is sufficient).

3. Send a **GET `/booking/{ID}`** request to verify the saved record.

### Expected Result
The endpoints respond with **HTTP `200 OK`**, return the exact `totalprice`
value (`22.33`) in the JSON response body, and persist `22.33` in
the database.

### Actual Result
The endpoints respond with **HTTP `200 OK`**, but truncate the decimal part
of `totalprice`, returning and storing `22` instead of `22.33`.

---

## Bug Report 9: Incorrect HTTP Status Code on UpdateBooking Failure

### Summary
The **PUT `/booking/{ID}`** endpoint (UpdateBooking) returns an HTTP `500`
status code instead of `400` when valid required fields are accompanied by
invalid data types in `firstname` and `lastname`.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PUT` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload with invalid data types in `firstname` and/or
`lastname`. For example:
```json
{
    "firstname": true,
    "lastname": -70,
    "totalprice": 889,
    "depositpaid": false,
    "bookingdates": {
        "checkin": "2026-11-16",
        "checkout": "2026-12-16"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server returns an **HTTP `500 Internal Server Error`** status code.

---

## Bug Report 10: UpdateBooking accepts invalid value for totalprice

### Summary
The **PUT `/booking/{ID}`** endpoint (UpdateBooking) accepts a JSON payload
with an array as a value of `totalprice` field, responding with
**HTTP `200 OK`** status code instead of **HTTP `400 Bad Request`**.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PUT` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload with the invalid value of `totalprice`. For example:
```json
{
    "firstname": "NAME",
    "lastname": "LASTNAME",
    "totalprice": [1,2,3],
    "depositpaid": false,
    "bookingdates": {
        "checkin": "2026-11-16",
        "checkout": "2026-12-16"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server returns an **HTTP `200 OK`** status code, indicating that
the booking was successfully updated.

---

## Bug Report 11: UpdateBooking accepts invalid value for depositpaid

### Summary
The **PUT `/booking/{ID}`** endpoint (UpdateBooking) accepts a JSON payload
with a string as a value of `depositpaid` field, responding with
**HTTP `200 OK`** status code instead of **HTTP `400 Bad Request`**.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PUT` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload with the invalid value of `depositpaid`. For example:
```json
{
    "firstname": "NAME",
    "lastname": "LASTNAME",
    "totalprice": 889,
    "depositpaid": "indeed",
    "bookingdates": {
        "checkin": "2026-11-16",
        "checkout": "2026-12-16"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server returns an **HTTP `200 OK`** status code, indicating that
the booking was successfully updated.

---

## Bug Report 12: UpdateBooking accepts invalid value for additionalneeds

### Summary
The **PUT `/booking/{ID}`** endpoint (UpdateBooking) accepts a JSON payload
with an invalid value (for example: `444`, `null`) for the `additionalneeds`
field, responding with **HTTP `200 OK`** status code instead of
**HTTP `400 Bad Request`**.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PUT` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload with `additionalneeds` field containing an invalid
value. For example:
```json
{
    "firstname": "NAME",
    "lastname": "LASTNAME",
    "totalprice": 889,
    "depositpaid": false,
    "bookingdates": {
        "checkin": "2026-11-16",
        "checkout": "2026-12-16"
    },
    "additionalneeds": null
}
```
4. Send a `GET` request to the `/booking/{ID}` endpoint to inspect the updated
booking data.

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server doesn't validate the field data type and returns an
**HTTP `200 OK`** status code, indicating that the booking was successfully
updated. A subsequent **GET `/booking/{ID}`** request confirms that the server
explicitly saved and returned `"additionalneeds": null` instead of rejecting
the non-string value.

---

## Bug Report 13: UpdateBooking accepts invalid values for bookingdates

### Summary
The **PUT `/booking/{ID}`** endpoint (UpdateBooking) accepts a JSON payload
where the `bookingdates` subfields contain non-date string, malformed dates
or a reversed date range, responding with **HTTP `200 OK`** instead of
**HTTP `400 Bad Request`**. For example:

1. invalid data type for `checkin`:
`{"checkin": "morning", "checkout": "2026-11-29"}`
2. invalid date format for `checkout`:
`{"checkin": "2026-11-12", "checkout": "01-12-2026"}`
3. `checkin` date is later than `checkout`:
`{"checkin": "2027-11-16", "checkout": "2026-11-25"}`

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PUT` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload where `bookingdates` field contains an invalid
value. For example:
```json
{
    "firstname": "NAME",
    "lastname": "LASTNAME",
    "totalprice": 889,
    "depositpaid": false,
    "bookingdates": {
        "checkin": "2027-11-16",
        "checkout": "2026-11-25"
    }
}
```

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server only checks that the `checkin` and `checkout` keys are present
inside `bookingdates` without validating their values or logic, and returns
an **HTTP `200 OK`** status code, updating the booking.

---

## Bug Report 14: PartialUpdateBooking accepts invalid values

### Summary
The **PATCH `/booking/{ID}`** endpoint (PartialUpdateBooking) accepts a JSON
payload with invalid values or `null` for all required and additional fields,
responding with **HTTP `200 OK`** status code instead of
**HTTP `400 Bad Request`**.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PATCH` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload with a field containing an invalid value.
For example:
```json
{
    "firstname": 33
}
```
4. Send a `GET` request to the `/booking/{ID}` endpoint to inspect the updated
booking data.

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server doesn't validate the field data type and returns an
**HTTP `200 OK`** status code, indicating that the booking was successfully
updated. A subsequent **GET `/booking/{ID}`** request confirms that the server
explicitly saved and returned the field invalid value (e.g. 33 or `null`)
instead of rejecting the request.

---

## Bug Report 15: PartialUpdateBooking accepts invalid values for bookingdates

### Summary
The **PATCH `/booking/{ID}`** endpoint (PartialUpdateBooking) accepts a JSON
payload where the `bookingdates` subfields contain non-date strings, malformed
dates or a reversed date range, responding with **HTTP `200 OK`** instead of
**HTTP `400 Bad Request`**.

### Preconditions
1. Obtain an authentication token via **POST `/auth`**.
2. Ensure a valid booking exists in the system (e.g., created via
**POST `/booking`**) and note its `bookingid`.

### Steps to Reproduce
1. Send a `PATCH` request to the `/booking/{ID}` endpoint.
2. Set the headers:
   * `Content-Type: application/json`
   * `Accept: application/json`
   * `Cookie: token=<valid_token>`
3. Provide a JSON payload where `bookingdates` field contains an invalid
value. For example:
```json
{
    "bookingdates": {
        "checkin": "yes",
        "checkout": "2026-11-29"
    }
}
```
4. Send a `GET` request to the `/booking/{ID}` endpoint to inspect the updated
booking data.

### Expected Result
The server should reject the request with an **HTTP `400 Bad Request`**
status code.

### Actual Result
The server does not check the value of request `bookingdates` field and saves
it without validating values or logic, returning an **HTTP `200 OK`** status
code, updating the booking.


