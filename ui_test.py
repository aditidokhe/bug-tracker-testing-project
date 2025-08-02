# ui_test.py

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()  # Make sure ChromeDriver is installed

driver.get("file:///C:/Users/hp/OneDrive/Desktop/bug-tracker-testing-project/index.html")

title_input = driver.find_element(By.ID, "bugTitle")
status_select = driver.find_element(By.ID, "bugStatus")
submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

title_input.send_keys("UI Bug Test")
status_select.send_keys("In Progress")
submit_btn.click()

time.sleep(2)

bugs = driver.find_elements(By.TAG_NAME, "li")
assert any("UI Bug Test" in bug.text for bug in bugs)

print("✅ UI Test Passed!")
driver.quit()