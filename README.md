# SauceDemo UI Tests - Playwright + Python

A small UI test automation project I built while learning test automation.
It tests [saucedemo.com](https://www.saucedemo.com), a public demo shop built for
practicing testing, so there is no real user data and no real money involved.

## What it tests

**Login (`tests/test_login.py`)**

- A valid login (`standard_user` / `secret_sauce`) opens the products page.
- A wrong password shows the "Username and password do not match" error.
- A blocked login is handled: empty username, empty password, and the locked out user
  each show their own error message.

**Cart (`tests/test_cart.py`)**

- Adding one product updates the cart badge to `1`.
- The cart page lists the product that was added.

## Tech stack

- **Python 3** - the language the tests are written in.
- **Playwright** - drives a real browser (Chromium by default) to click and type like a user.
- **pytest** - runs the tests, reports pass/fail, and lets me parametrize the same test with different data.
- **pytest-playwright** - connects Playwright to pytest and gives each test a fresh `page` object.

## Project structure

```
.
├── conftest.py          # shared fixtures (the logged-in page)
├── pytest.ini           # base URL, so tests can use page.goto("/")
├── requirements.txt     # dependencies
└── tests/
    ├── test_login.py    # login scenarios
    └── test_cart.py     # cart scenarios
```

## How to run it

```bash
# 1. create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt

# 3. install the browser Playwright drives
playwright install chromium

# 4. run the tests
pytest
```

Useful options:

```bash
pytest -v                                  # show each test name
pytest tests/test_login.py                 # run one file
pytest --headed                            # watch the browser while it runs
pytest --slowmo 500 --headed               # slow each step down, easier to follow
```

## What I'm practicing here

- Finding elements with stable selectors (IDs and `data-test` attributes) instead of
  brittle text matching.
- Letting Playwright wait for the app to change state with `expect()` assertions
  (they retry until they pass or time out) instead of using `sleep`.
- Keeping tests independent: each test starts from a clean browser context.
- Reusing setup with a pytest fixture instead of repeating the login steps.
- Reading the failure output and turning it into a clear assertion message.

## Next steps

- Add a checkout flow test (cart -> checkout form -> order confirmation).
- Run the suite in GitHub Actions on every push.
- Add screenshots on failure with `pytest-screenshot` style hooks.
