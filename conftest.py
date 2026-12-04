"""Shared setup for all tests."""

import re

import pytest
from playwright.sync_api import expect


@pytest.fixture
def logged_in_page(page):
    """Open saucedemo, log in as the standard user, and return the page.

    Tests that need a logged-in session ask for this fixture instead of
    repeating the login steps.
    """
    page.goto("/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # Wait until the app really moved to the products page.
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    return page
