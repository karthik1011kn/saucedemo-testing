import os

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://www.saucedemo.com/"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    # Stop Chrome's password popups from blocking clicks
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if os.getenv("CI"):
        options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    d.get(URL)
    yield d
    d.quit()


def click(d, css):
    WebDriverWait(d, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, css))).click()


def type_in(d, css, text):
    WebDriverWait(d, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, css))).send_keys(text)


def text_of(d, css):
    return WebDriverWait(d, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, css))).text


def login(d, user="standard_user", password="secret_sauce"):
    type_in(d, "#user-name", user)
    type_in(d, "#password", password)
    click(d, "#login-button")


def add_backpack(d):
    login(d)
    click(d, "#add-to-cart-sauce-labs-backpack")


def test_tc01_valid_login(driver):
    login(driver)
    assert text_of(driver, ".title") == "Products"


@pytest.mark.parametrize("user,password,message", [
    ("standard_user", "wrong", "do not match"),       # TC02
    ("locked_out_user", "secret_sauce", "locked out"),  # TC03
    ("", "", "Username is required"),                 # TC04
])
def test_invalid_login(driver, user, password, message):
    login(driver, user, password)
    assert message in text_of(driver, "[data-test='error']")


def test_tc05_add_to_cart(driver):
    add_backpack(driver)
    assert text_of(driver, ".shopping_cart_badge") == "1"


def test_tc06_remove_from_cart(driver):
    add_backpack(driver)
    click(driver, "#remove-sauce-labs-backpack")
    assert not driver.find_elements(By.CSS_SELECTOR, ".shopping_cart_badge")


def start_checkout(d):
    add_backpack(d)
    click(d, ".shopping_cart_link")
    click(d, "#checkout")


def test_tc07_checkout_missing_postcode(driver):
    start_checkout(driver)
    type_in(driver, "#first-name", "Test")
    type_in(driver, "#last-name", "User")
    click(driver, "#continue")
    assert "Postal Code is required" in text_of(driver, "[data-test='error']")


def test_tc08_complete_checkout(driver):
    start_checkout(driver)
    type_in(driver, "#first-name", "Test")
    type_in(driver, "#last-name", "User")
    type_in(driver, "#postal-code", "560001")
    click(driver, "#continue")
    click(driver, "#finish")
    assert text_of(driver, ".complete-header") == "Thank you for your order!"
