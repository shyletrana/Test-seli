from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://127.0.0.1:8000/user_login/")
# time.sleep(3)
# email=driver.find_element(By.NAME,"email")
# email.send_keys("tra@gmail.com")
# email.send_keys(Keys.CONTROL,"a")
# email.send_keys(Keys.DELETE)
# time.sleep(3)
# driver.quit()


driver=webdriver.Chrome()
driver.maximize_window()
driver.get("http://127.0.0.1:8000/user_login/")
time.sleep(3)
email=driver.find_element(By.NAME,"email")
email.send_keys("tra@gmail.com")
email.send_keys(Keys.SHIFT,"1")

time.sleep(3)
driver.quit()

