from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/user_login/")
time.sleep(1)
driver.find_element(By.NAME,"email").send_keys("traa@gmail.com")
driver.find_element(By.NAME,"password").send_keys("tra&&")  
error=driver.find_element(By.CLASS_NAME,"error-message")
print(error.is_displayed())
if error.is_displayed():
    print("error")
time.sleep(10)

login=driver.find_element(By.TAG_NAME,"button")
print(login.is_enabled())
if login.is_enabled():
    print("enable")
else:
    print("disable")