
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_signup(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.ID, "signin2").click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "signInModal"))
    )


def test_signup_button_visible(driver):
    driver.get("https://www.demoblaze.com/")
    assert driver.find_element(By.ID, "signin2").is_displayed()


def test_signup_modal_opens(driver):
    open_signup(driver)
    assert driver.find_element(By.ID, "signInModal").is_displayed()


def test_signup_username_field(driver):
    open_signup(driver)
    assert driver.find_element(By.ID, "sign-username").is_displayed()


def test_signup_password_field(driver):
    open_signup(driver)
    assert driver.find_element(By.ID, "sign-password").is_displayed()


def test_signup_username_input(driver):
    open_signup(driver)
    field = driver.find_element(By.ID, "sign-username")
    field.send_keys("TestUser123")
    assert field.get_attribute("value") == "TestUser123"


def test_signup_password_input(driver):
    open_signup(driver)
    field = driver.find_element(By.ID, "sign-password")
    field.send_keys("TestPass123")
    assert field.get_attribute("value") == "TestPass123"


def test_signup_button_visible_in_modal(driver):
    open_signup(driver)
    button = driver.find_element(
        By.XPATH, "//button[text()='Sign up']"
    )
    assert button.is_displayed()


def test_signup_close_button_visible(driver):
    open_signup(driver)
    button = driver.find_element(
        By.XPATH, "//div[@id='signInModal']//button[text()='Close']"
    )
    assert button.is_displayed()


def test_signup_empty_fields(driver):
    open_signup(driver)
    driver.find_element(
        By.XPATH, "//button[text()='Sign up']"
    ).click()
    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text == "Please fill out Username and Password."
    alert.accept()


def test_signup_modal_closes(driver):
    open_signup(driver)
    driver.find_element(
        By.XPATH, "//div[@id='signInModal']//button[text()='Close']"
    ).click()
    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.ID, "signInModal"))
    )
    assert not driver.find_element(By.ID, "signInModal").is_displayed()
