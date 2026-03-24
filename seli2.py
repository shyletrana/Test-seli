from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("http://127.0.0.1:8000/")
print("l")
time.sleep(3)
email_input=driver.find_element(By.NAME,"txtEmail")
#clear before passord
email_input.clear()
email_input.send_keys("trana@gmail.com")
time.sleep(5)

email_input=driver.find_element(By.NAME,"txtPassword")
#clear before passord
email_input.clear()
email_input.send_keys("trana&&03")
time.sleep(5)

login_button=driver.find_element(By.CLASS_NAME,"btn")
login_button.click()
time.sleep(3)


driver.get("http://127.0.0.1:8000/home")
print("l")
time.sleep(3)


driver.get("http://127.0.0.1:8000/deals/")
driver.refresh()
print("u")
time.sleep(3)

driver.back()

driver.get("http://127.0.0.1:8000/my_orders/")
driver.refresh()
print("u")
time.sleep(3)


driver.back()

driver.get("http://127.0.0.1:8000/wishlist/")
driver.refresh()
print("u")
time.sleep(3)
driver.back()

driver.get("http://127.0.0.1:8000/ProfileEdit/")
driver.maximize_window()
driver.refresh()
print("u")
time.sleep(3)

driver.back()

