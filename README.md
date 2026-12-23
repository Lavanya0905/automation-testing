# Banking API & SauceDemo Automation

Python automation tests covering a Flask banking API (`GET` and `POST` checks with `requests`) and SauceDemo UI flows driven by Excel data (`openpyxl`).

## Project Structure

```text
├── banking-api-automation/
│   ├── bank_app.py          # Local Flask banking API (port 5001)
│   ├── test_bank_get.py     # GET endpoint test (account balance)
│   └── test_bank_post.py    # POST endpoint test (add beneficiary)
└── saucedemo-testing/
    ├── saucedemo.py         # Selenium UI automation script
    └── test.xlsx            # Excel test data
```

## Prerequisites

- Python 3
- Packages: `flask`, `requests`, `selenium`, `openpyxl`, `pytest`

Install all required packages:

```powershell
py -m pip install flask requests selenium openpyxl pytest
```

## Running the Tests

### 1. Banking API Automation

Start the Flask server in one terminal:

```powershell
cd banking-api-automation
py bank_app.py
```

In a second terminal, run the API test scripts against `http://127.0.0.1:5001`:

```powershell
cd banking-api-automation
py test_bank_get.py
py test_bank_post.py
```

Both requests include the `Authorization: Bearer demo-token-123` header:
- `GET /api/accounts/101/balance` checks for status `200` and the account balance fields.
- `POST /api/beneficiaries` sends `name` and `account_number` as JSON and checks for status `201`.

### 2. SauceDemo UI Automation

Run from inside `saucedemo-testing` so `saucedemo.py` finds `test.xlsx`:

```powershell
cd saucedemo-testing
py saucedemo.py
```
