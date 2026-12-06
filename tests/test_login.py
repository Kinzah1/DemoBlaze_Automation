
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_login(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.ID, "login2").click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "logInModal"))
    )


def test_login_button_visible(driver):
    driver.get("https://www.demoblaze.com/")
    assert driver.find_element(By.ID, "login2").is_displayed()


def test_login_modal_opens(driver):
    open_login(driver)
    assert driver.find_element(By.ID, "logInModal").is_displayed()


def test_login_username_field(driver):
    open_login(driver)
    assert driver.find_element(By.ID, "loginusername").is_displayed()


def test_login_password_field(driver):
    open_login(driver)
    assert driver.find_element(By.ID, "loginpassword").is_displayed()


def test_login_username_input(driver):
    open_login(driver)
    field = driver.find_element(By.ID, "loginusername")
    field.send_keys("TestUser123")
    assert field.get_attribute("value") == "TestUser123"


def test_login_password_input(driver):
    open_login(driver)
    field = driver.find_element(By.ID, "loginpassword")
    field.send_keys("TestPass123")
    assert field.get_attribute("value") == "TestPass123"


def test_login_button_in_modal(driver):
    open_login(driver)
    button = driver.find_element(
        By.XPATH, "//button[text()='Log in']"
    )
    assert button.is_displayed()


def test_login_empty_fields(driver):
    open_login(driver)
    driver.find_element(
        By.XPATH, "//button[text()='Log in']"
    ).click()
    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text == "Please fill out Username and Password."
    alert.accept()


def test_login_invalid_credentials(driver):
    open_login(driver)
    driver.find_element(By.ID, "loginusername").send_keys(
        "InvalidUser987654"
    )
    driver.find_element(By.ID, "loginpassword").send_keys(
        "WrongPassword987"
    )
    driver.find_element(
        By.XPATH, "//button[text()='Log in']"
    ).click()
    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text == "User does not exist."
    alert.accept()


def test_login_close_button(driver):
    open_login(driver)
    button = driver.find_element(
        By.XPATH, "//div[@id='logInModal']//button[text()='Close']"
    )
    assert button.is_displayed()
