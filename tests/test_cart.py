"""Cart tests for saucedemo.com."""

import re

from playwright.sync_api import expect


def test_adding_one_product_updates_the_cart_badge(logged_in_page):
    page = logged_in_page

    page.locator("#add-to-cart-sauce-labs-backpack").click()

    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_cart_page_lists_the_added_product(logged_in_page):
    page = logged_in_page

    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()

    expect(page).to_have_url(re.compile(r"/cart\.html$"))
    expect(page.locator(".cart_item")).to_have_count(1)
    expect(page.locator(".cart_item .inventory_item_name")).to_have_text("Sauce Labs Backpack")
