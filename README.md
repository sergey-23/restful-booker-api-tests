# Restful-Booker API Test Automation

Automated API test suite for the [Restful-Booker](https://restful-booker.herokuapp.com) application using **Python**, **Pytest**, **Requests**, and **JSON Schema**.

## Tech Stack
* **Python 3.12+**
* **Pytest** — test runner, fixtures, parametrization, and `xfail` markers
* **Requests** — HTTP client for API calls
* **JSON Schema** — response contract validation

## Project Structure
```text
├── schemas/                 # JSON schemas for response validation
│   └── booking_schemas.py
├── tests/                   # Test suites (positive, negative, E2E)
│   ├── conftest.py          # Pytest fixtures (auth token, booking setup/teardown)
│   ├── test_auth.py
│   ├── invalid_tokens.py
│   ├── negative/
│   │   ├── test_CreateBooking.py
│   │   ├── test_DeleteBooking.py
│   │   ├── test_GetBooking.py
│   │   ├── test_PartialUpdateBooking.py
│   │   └── test_UpdateBooking.py
│   └── positive/
│       ├── test_Booking.py
│       ├── test_bug_totalprice_float.py
│       └── test_end_to_end.py
├── BUG_REPORTS.md           # Detailed bug reports for discovered API defects
├── pytest.ini               # Pytest configuration (xfail_strict = true)
└── requirements.txt         # Project dependencies
```

## Key Features
* **Full CRUD & E2E Coverage:** Tests for `CreateToken`, `GetBookingIds`, `GetBooking`, `CreateBooking`, `UpdateBooking`, `PartialUpdateBooking`, and `DeleteBooking`.
* **Contract Validation:** Strict response structure and data type checks via `jsonschema`.
* **Data Persistence Verification:** Validates database state changes using follow-up `GET` requests after `POST`, `PUT`, `PATCH`, and `DELETE` operations.
* **Known Bugs Tracking:** Negative scenarios reproducing actual API defects are marked with `@pytest.mark.xfail` and linked to detailed reports in [BUG_REPORTS.md](./BUG_REPORTS.md).

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/sergey-23/restful-booker-api-tests.git
cd restful-booker-api-tests
```

### 2. Create and activate a virtual environment
```bash
# Linux / macOS
python3 -m venv .venv
source venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run tests
```bash
pytest -v
```
