"""Login tests for saucedemo.com."""

import re

import pytest
from playwright.sync_api import expect


def test_valid_login_opens_products_page(page):
    page.goto("/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator(".title")).to_have_text("Products")


def test_wrong_password_shows_error(page):
    page.goto("/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("not_the_right_password")
    page.locator("#login-button").click()

    error = page.locator('[data-test="error"]')

    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),
    ],
    ids=["no-username", "no-password", "locked-out-user"],
)
def test_blocked_logins_show_their_error(page, username, password, expected_error):
    page.goto("/")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()

    error = page.locator('[data-test="error"]')

    expect(error).to_be_visible()
    expect(error).to_contain_text(expected_error)
