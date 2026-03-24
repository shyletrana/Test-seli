from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/user_login/")
wait=WebDriverWait(driver,10)
email=wait.until(EC.presence_of_element_located((By.NAME,"email")))
email.send_keys("tra@gmail.com")
entered_value=email.get_attribute("value")
assert entered_value=="tra@gmail.com"
print("Test passed")
driver.quit()