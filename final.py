from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.demoblaze.com/")

    wait = WebDriverWait(driver, 10)

    # Click Phones category
    wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Phones"))
    ).click()

    # Find and open HTC One M9
    products = wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "card-title"))
    )

    for product in products:
        if product.text.strip() == "HTC One M9":
            product.click()
            break

    # Get product price
    price = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "price-container"))
    ).text

    print("Price:", price)

    expected_price = "$700"

    if expected_price in price:
        print("TEST PASSED")
    else:
        print("TEST FAILED")

finally:
    driver.quit()