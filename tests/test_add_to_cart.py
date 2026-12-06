
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_product(driver):
    driver.get("https://www.demoblaze.com/")

    product = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".card-title a"))
    )
    product.click()

    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Add to cart"))
    )


def test_add_to_cart_button_visible(driver):
    open_product(driver)
    button = driver.find_element(By.LINK_TEXT, "Add to cart")
    assert button.is_displayed()


def test_add_to_cart_button_enabled(driver):
    open_product(driver)
    button = driver.find_element(By.LINK_TEXT, "Add to cart")
    assert button.is_enabled()


def test_add_product_to_cart(driver):
    open_product(driver)
    driver.find_element(By.LINK_TEXT, "Add to cart").click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text == "Product added"
    alert.accept()


def test_add_to_cart_alert_present(driver):
    open_product(driver)
    driver.find_element(By.LINK_TEXT, "Add to cart").click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text != ""
    alert.accept()


def test_cart_navigation_visible(driver):
    driver.get("https://www.demoblaze.com/")
    cart = driver.find_element(By.ID, "cartur")
    assert cart.is_displayed()


def test_cart_navigation_click(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.ID, "cartur").click()

    WebDriverWait(driver, 10).until(EC.url_contains("cart.html"))
    assert "cart.html" in driver.current_url


def test_add_to_cart_from_homepage(driver):
    open_product(driver)
    assert "prod.html" in driver.current_url

    driver.find_element(By.LINK_TEXT, "Add to cart").click()
    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert.accept()


def test_add_to_cart_from_product_page(driver):
    open_product(driver)
    assert "prod.html" in driver.current_url


def test_add_to_cart_button_text(driver):
    open_product(driver)
    button = driver.find_element(By.LINK_TEXT, "Add to cart")
    assert button.text == "Add to cart"


def test_product_page_cart_link(driver):
    open_product(driver)
    cart = driver.find_element(By.ID, "cartur")
    assert cart.is_displayed()
