from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("http://127.0.0.1:8000/admin/login/")
time.sleep(3)

driver.switch_to.active_element.send_keys(Keys.TAB)

# email=driver.find_element(By.NAME,"email")
# email.clear()
driver.switch_to.active_element.send_keys("shy@gmail.com",Keys.TAB)
# email.send_keys("shy@gmail.com")
# email.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("shy&&",Keys.ENTER)
time.sleep(3)

driver.get("http://127.0.0.1:8000/organizer_register")
driver.maximize_window()
driver.switch_to.active_element.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("leee",Keys.TAB)
driver.switch_to.active_element.send_keys("leee@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("leee&&",Keys.TAB)
driver.switch_to.active_element.send_keys("1234567898",Keys.ENTER)
time.sleep(3)

driver.get("http://127.0.0.1:8000/login/")
driver.maximize_window()
driver.switch_to.active_element.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("leee@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("leee&&",Keys.ENTER)
time.sleep(3)

driver.get("http://127.0.0.1:8000/user_register/")
driver.maximize_window()
driver.switch_to.active_element.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("traa",Keys.TAB)
driver.switch_to.active_element.send_keys("traa@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("traa&&",Keys.TAB)
driver.switch_to.active_element.send_keys("1234567898",Keys.ENTER)
time.sleep(3)

driver.get("http://127.0.0.1:8000/user_login/")
driver.maximize_window()
driver.switch_to.active_element.send_keys("traa@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("traa&&",Keys.TAB)
time.sleep(3)