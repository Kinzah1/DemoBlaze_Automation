
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_cart(driver):
    driver.get("https://www.demoblaze.com/cart.html")

    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "tbodyid"))
    )


def add_product(driver):
    driver.get("https://www.demoblaze.com/")

    product = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".card-title a"))
    )
    product.click()

    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Add to cart"))
    )

    driver.find_element(By.LINK_TEXT, "Add to cart").click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert.accept()


def test_cart_page_opens(driver):
    open_cart(driver)
    assert "cart.html" in driver.current_url


def test_cart_title_visible(driver):
    open_cart(driver)
    title = driver.find_element(By.TAG_NAME, "h2")
    assert title.is_displayed()


def test_cart_table_visible(driver):
    open_cart(driver)
    table = driver.find_element(By.ID, "tbodyid")
    assert table is not None


def test_cart_place_order_button(driver):
    open_cart(driver)
    button = driver.find_element(
        By.XPATH, "//button[normalize-space()='Place Order']"
    )
    assert button.is_displayed()


def test_cart_total_visible(driver):
    add_product(driver)
    open_cart(driver)

    total = WebDriverWait(driver, 15).until(
        lambda d: (
            d.find_element(By.ID, "totalp")
            if d.find_element(By.ID, "totalp").is_displayed()
            and d.find_element(By.ID, "totalp").text.strip() != ""
            else False
        )
    )

    assert total.text.strip() != ""


def test_cart_product_added(driver):
    add_product(driver)
    open_cart(driver)

    row = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#tbodyid tr"))
    )
    assert row.is_displayed()


def test_cart_product_name(driver):
    add_product(driver)
    open_cart(driver)

    name = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#tbodyid tr td:nth-child(2)")
        )
    )
    assert name.text != ""


def test_cart_product_price(driver):
    add_product(driver)
    open_cart(driver)

    price = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#tbodyid tr td:nth-child(3)")
        )
    )
    assert price.text != ""


def test_cart_delete_button(driver):
    add_product(driver)
    open_cart(driver)

    delete = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#tbodyid tr td a")
        )
    )
    assert delete.is_displayed()


def test_cart_home_navigation(driver):
    open_cart(driver)

    home_logo = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "nava"))
    )
    home_logo.click()

    WebDriverWait(driver, 10).until(EC.title_is("STORE"))
    assert driver.title == "STORE"
