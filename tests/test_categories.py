
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_categories_section_visible(driver):
    driver.get("https://www.demoblaze.com/")
    categories = driver.find_element(By.ID, "cat")
    assert categories.is_displayed()


def test_phones_category_visible(driver):
    driver.get("https://www.demoblaze.com/")
    phones = driver.find_element(By.LINK_TEXT, "Phones")
    assert phones.is_displayed()


def test_laptops_category_visible(driver):
    driver.get("https://www.demoblaze.com/")
    laptops = driver.find_element(By.LINK_TEXT, "Laptops")
    assert laptops.is_displayed()


def test_monitors_category_visible(driver):
    driver.get("https://www.demoblaze.com/")
    monitors = driver.find_element(By.LINK_TEXT, "Monitors")
    assert monitors.is_displayed()


def test_phones_category_click(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.LINK_TEXT, "Phones").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "card"))
    )
    assert len(driver.find_elements(By.CLASS_NAME, "card")) > 0


def test_laptops_category_click(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.LINK_TEXT, "Laptops").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "card"))
    )
    assert len(driver.find_elements(By.CLASS_NAME, "card")) > 0


def test_monitors_category_click(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.LINK_TEXT, "Monitors").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "card"))
    )
    assert len(driver.find_elements(By.CLASS_NAME, "card")) > 0


def test_category_links_count(driver):
    driver.get("https://www.demoblaze.com/")
    categories = driver.find_elements(
        By.CSS_SELECTOR, "#cat ~ a.list-group-item"
    )
    assert len(categories) >= 3


def test_home_navigation_logo_visible(driver):
    driver.get("https://www.demoblaze.com/")
    home_logo = driver.find_element(By.ID, "nava")
    assert home_logo.is_displayed()


def test_home_navigation_logo_click(driver):
    driver.get("https://www.demoblaze.com/")
    driver.find_element(By.LINK_TEXT, "Laptops").click()

    home_logo = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "nava"))
    )
    home_logo.click()

    WebDriverWait(driver, 10).until(EC.title_is("STORE"))
    assert driver.title == "STORE"
