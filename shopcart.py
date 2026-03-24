from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium .webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("http://127.0.0.1:8000/")
time.sleep(3)

driver.switch_to.active_element.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("shy",Keys.TAB)
driver.switch_to.active_element.send_keys("shy&&&",Keys.ENTER)
time.sleep(3)

driver.get("http://127.0.0.1:8000/ProfileEdit/")
driver.maximize_window()

email=driver.find_element(By.NAME,"username")
email.clear()
email.send_keys("trana")
driver.switch_to.active_element.send_keys(Keys.TAB)
# driver.switch_to.active_element.send_keys("trana",Keys.TAB)
driver.switch_to.active_element.send_keys("trana@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("9898765432",Keys.TAB)
driver.switch_to.active_element.send_keys("user",Keys.TAB)
driver.switch_to.active_element.send_keys("trana&&03",Keys.ENTER)
time.sleep(3)