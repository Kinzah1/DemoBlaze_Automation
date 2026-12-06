
from selenium.webdriver.common.by import By


def test_logout_button_not_visible_before_login(driver):
    driver.get("https://www.demoblaze.com/")
    logout = driver.find_element(By.ID, "logout2")
    assert not logout.is_displayed()


def test_login_button_visible_before_login(driver):
    driver.get("https://www.demoblaze.com/")
    login = driver.find_element(By.ID, "login2")
    assert login.is_displayed()


def test_signup_button_visible_before_login(driver):
    driver.get("https://www.demoblaze.com/")
    signup = driver.find_element(By.ID, "signin2")
    assert signup.is_displayed()


def test_logout_link_exists(driver):
    driver.get("https://www.demoblaze.com/")
    logout = driver.find_element(By.ID, "logout2")
    assert logout is not None


def test_homepage_logo_navigation(driver):
    driver.get("https://www.demoblaze.com/")
    home_logo = driver.find_element(By.ID, "nava")
    home_logo.click()

    assert driver.title == "STORE"
