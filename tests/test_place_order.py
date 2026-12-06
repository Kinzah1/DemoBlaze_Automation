
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_order_modal(driver):
    driver.get("https://www.demoblaze.com/cart.html")

    button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Place Order']")
        )
    )
    button.click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "orderModal"))
    )


def test_place_order_button_visible(driver):
    driver.get("https://www.demoblaze.com/cart.html")

    button = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//button[normalize-space()='Place Order']")
        )
    )
    assert button.is_displayed()


def test_place_order_modal_opens(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "orderModal").is_displayed()


def test_order_name_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "name").is_displayed()


def test_order_country_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "country").is_displayed()


def test_order_city_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "city").is_displayed()


def test_order_card_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "card").is_displayed()


def test_order_month_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "month").is_displayed()


def test_order_year_field(driver):
    open_order_modal(driver)
    assert driver.find_element(By.ID, "year").is_displayed()


def test_order_name_input(driver):
    open_order_modal(driver)
    field = driver.find_element(By.ID, "name")
    field.send_keys("Test User")
    assert field.get_attribute("value") == "Test User"


def test_order_purchase_button_visible(driver):
    open_order_modal(driver)
    button = driver.find_element(
        By.XPATH, "//button[normalize-space()='Purchase']"
    )
    assert button.is_displayed()


def test_order_close_button_visible(driver):
    open_order_modal(driver)
    button = driver.find_element(
        By.XPATH,
        "//div[@id='orderModal']//button[normalize-space()='Close']"
    )
    assert button.is_displayed()


def test_order_modal_close(driver):
    open_order_modal(driver)

    driver.find_element(
        By.XPATH,
        "//div[@id='orderModal']//button[normalize-space()='Close']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.ID, "orderModal"))
    )

    assert not driver.find_element(By.ID, "orderModal").is_displayed()
