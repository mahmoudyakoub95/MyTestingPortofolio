from datetime import datetime
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


# Start Chrome and open the practice website.
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.automationexercise.com/")
time.sleep(2)

# Check the home page and open the signup page.
assert "Automation Exercise" in driver.title
driver.find_element(By.LINK_TEXT, "Signup / Login").click()
time.sleep(2)

# Check that the signup form is visible.
assert "New User Signup!" in driver.page_source

# Enter a name and a fresh email address for this run.
name = "Selenium Student"
email = "student" + datetime.now().strftime("%Y%m%d%H%M%S%f") + "@example.com"

driver.find_element(By.NAME, "name").send_keys(name)
driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-email']").send_keys(email)
driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-button']").click()
time.sleep(2)

# Check that the account information form is visible.
assert "ENTER ACCOUNT INFORMATION" in driver.page_source.upper()

# Enter account information.
driver.find_element(By.ID, "id_gender1").click()
driver.find_element(By.ID, "password").send_keys("PracticePass123!")
Select(driver.find_element(By.ID, "days")).select_by_value("10")
Select(driver.find_element(By.ID, "months")).select_by_value("5")
Select(driver.find_element(By.ID, "years")).select_by_value("1995")

# Enter address information.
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

# Create the account and check the confirmation.
driver.find_element(By.CSS_SELECTOR, "[data-qa='create-account']").click()
time.sleep(2)
assert "ACCOUNT CREATED!" in driver.page_source.upper()

# Continue and check that the user is logged in.
driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()
time.sleep(2)
assert "LOGGED IN AS " + name.upper() in driver.page_source.upper()

# Delete the practice account and check the confirmation.
driver.find_element(By.LINK_TEXT, "Delete Account").click()
time.sleep(2)
assert "ACCOUNT DELETED!" in driver.page_source.upper()

driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()
driver.quit()
