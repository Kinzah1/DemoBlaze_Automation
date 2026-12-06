
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_first_product(driver):
    driver.get("https://www.demoblaze.com/")
    product = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".card-title a"))
    )
    product.click()
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "name"))
    )


def test_product_name_visible(driver):
    open_first_product(driver)
    name = driver.find_element(By.CLASS_NAME, "name")
    assert name.is_displayed()


def test_product_price_visible(driver):
    open_first_product(driver)
    price = driver.find_element(By.CLASS_NAME, "price-container")
    assert price.is_displayed()


def test_product_description_visible(driver):
    open_first_product(driver)
    description = driver.find_element(By.ID, "more-information")
    assert description.is_displayed()


def test_product_image_visible(driver):
    open_first_product(driver)
    image = driver.find_element(By.CSS_SELECTOR, ".item img")
    assert image.is_displayed()


def test_product_details_url(driver):
    open_first_product(driver)
    assert "prod.html" in driver.current_url


def test_add_to_cart_button_visible(driver):
    open_first_product(driver)
    button = driver.find_element(By.LINK_TEXT, "Add to cart")
    assert button.is_displayed()


def test_product_name_not_empty(driver):
    open_first_product(driver)
    name = driver.find_element(By.CLASS_NAME, "name")
    assert name.text != ""


def test_product_price_not_empty(driver):
    open_first_product(driver)
    price = driver.find_element(By.CLASS_NAME, "price-container")
    assert price.text != ""


def test_product_description_not_empty(driver):
    open_first_product(driver)
    description = driver.find_element(By.ID, "more-information")
    assert description.text != ""


def test_product_details_page_loads(driver):
    open_first_product(driver)
    assert driver.find_element(By.ID, "tbodyid").is_displayed()
