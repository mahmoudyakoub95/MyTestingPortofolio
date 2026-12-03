from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 30)

driver.get("https://www.automationexercise.com/")

# Check that the home page has loaded.
wait.until(lambda browser: "AUTOMATION EXERCISE" in browser.title.upper())

# Open the signup page.
wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
).click()

# Check that the signup form is visible.
wait.until(
    lambda browser: "NEW USER SIGNUP!" in
    browser.find_element(By.TAG_NAME, "body").text.upper()
)

# Enter a name and a new email address for this run.
name = "Selenium Student"
email = "student" + datetime.now().strftime("%Y%m%d%H%M%S%f") + "@example.com"

driver.find_element(By.NAME, "name").send_keys(name)
driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-email']").send_keys(email)
driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-button']").click()

# Wait for the account information form.
wait.until(
    lambda browser: "ENTER ACCOUNT INFORMATION" in
    browser.find_element(By.TAG_NAME, "body").text.upper()
)

# Fill in the account information.
driver.find_element(By.ID, "id_gender1").click()
driver.find_element(By.ID, "password").send_keys("PracticePass123!")

Select(driver.find_element(By.ID, "days")).select_by_value("10")
Select(driver.find_element(By.ID, "months")).select_by_value("5")
Select(driver.find_element(By.ID, "years")).select_by_value("1995")

# Select both checkboxes with JavaScript so the ad overlay cannot intercept the clicks.
for checkbox_id in ["newsletter", "optin"]:
    checkbox = driver.find_element(By.ID, checkbox_id)

    if not checkbox.is_selected():
        driver.execute_script("arguments[0].click();", checkbox)

# Fill in the address information.
driver.find_element(By.ID, "first_name").send_keys("Selenium")
driver.find_element(By.ID, "last_name").send_keys("Student")
driver.find_element(By.ID, "company").send_keys("Practice Company")
driver.find_element(By.ID, "address1").send_keys("1 Test Street")
driver.find_element(By.ID, "address2").send_keys("Apartment 2")

Select(driver.find_element(By.ID, "country")).select_by_visible_text("Canada")

driver.find_element(By.ID, "state").send_keys("Ontario")
driver.find_element(By.ID, "city").send_keys("Toronto")
driver.find_element(By.ID, "zipcode").send_keys("M5V 2T6")
driver.find_element(By.ID, "mobile_number").send_keys("4165550123")

# Create the account and wait for the confirmation.
driver.find_element(By.CSS_SELECTOR, "[data-qa='create-account']").click()

wait.until(
    lambda browser: "ACCOUNT CREATED!" in
    browser.find_element(By.TAG_NAME, "body").text.upper()
)

# Continue and check that the user is logged in.
driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()

wait.until(
    lambda browser: "LOGGED IN AS " + name.upper() in
    browser.find_element(By.TAG_NAME, "body").text.upper()
)

# Delete the account and check the confirmation.
driver.find_element(By.LINK_TEXT, "Delete Account").click()

wait.until(
    lambda browser: "ACCOUNT DELETED!" in
    browser.find_element(By.TAG_NAME, "body").text.upper()
)

driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()
driver.quit()
