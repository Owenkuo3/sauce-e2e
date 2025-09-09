import pytest

BASE_URL = "https://www.saucedemo.com/"

@pytest.mark.e2e
def test_login_add_to_cart_checkout_overview(page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")
    assert "inventory" in page.url

    page.get_by_role("button", name="Add to cart", exact=False).first.click()

    page.locator(".shopping_cart_link").click()
    page.wait_for_url("**/cart.html")
    assert page.locator(".cart_item").count() >= 1

    page.get_by_role("button", name="Checkout").click()
    page.wait_for_url("**/checkout-step-one.html")
    page.fill('[data-test="firstName"]', "Owen")
    page.fill('[data-test="lastName"]', "Kuo")
    page.fill('[data-test="postalCode"]', "100")
    page.get_by_role("button", name="Continue").click()
    page.wait_for_url("**/checkout-step-two.html")

    assert "checkout-step-two" in page.url
    assert page.locator(".cart_item").count() >= 1

@pytest.mark.negative
def test_login_with_wrong_password_shows_error(page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()
    error = page.locator('[data-test="error"]')
    error.wait_for()
    assert "Epic sadface" in error.inner_text()
