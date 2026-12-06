
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_homepage_opens(driver):
    driver.get("https://www.demoblaze.com/")
    assert driver.title == "STORE"


def test_homepage_url(driver):
    driver.get("https://www.demoblaze.com/")
    assert "demoblaze.com" in driver.current_url


def test_homepage_logo(driver):
    driver.get("https://www.demoblaze.com/")
    logo = driver.find_element(By.ID, "nava")
    assert logo.is_displayed()


def test_homepage_navigation_links(driver):
    driver.get("https://www.demoblaze.com/")
    links = driver.find_elements(By.CSS_SELECTOR, "#navbarExample a")
    assert len(links) >= 5


def test_homepage_product_section(driver):
    driver.get("https://www.demoblaze.com/")
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CLASS_NAME, "card"))
    )
    products = driver.find_elements(By.CLASS_NAME, "card")
    assert len(products) > 0


def test_homepage_categories(driver):
    driver.get("https://www.demoblaze.com/")
    categories = driver.find_elements(
        By.CLASS_NAME, "list-group-item"
    )
    assert len(categories) >= 3


def test_homepage_next_button(driver):
    driver.get("https://www.demoblaze.com/")
    next_button = driver.find_element(By.ID, "next2")
    assert next_button.is_displayed()


def test_homepage_footer(driver):
    driver.get("https://www.demoblaze.com/")
    footer = driver.find_element(By.TAG_NAME, "footer")
    assert footer.is_displayed()
