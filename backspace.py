from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium .webdriver.common.keys import Keys
import time

# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://127.0.0.1:8000/user_login/")
# time.sleep(3)
# user=driver.find_element(By.NAME,"email")
# user.clear()
# user.send_keys("tra@gmail.comA")
# user.send_keys(Keys.BACK_SPACE)
# time.sleep(3)
# user=driver.find_element(By.NAME,"password")
# user.clear()
# user.send_keys("tra&&")
# time.sleep(3)
# log=driver.find_element(By.XPATH,"//button[text()='Login']")
# log.click()
# time.sleep(3)



#Arrow keys
# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://127.0.0.1:8000/user_login/")
# time.sleep(3)
# user=driver.find_element(By.NAME,"email")
# user.clear()
# user.send_keys("traa@gmail.com")
# for i in range(10):
#     user.send_keys(Keys.ARROW_LEFT)
# user.send_keys(Keys.BACK_SPACE)
# time.sleep(3)
# user=driver.find_element(By.NAME,"password")
# user.clear()
# user.send_keys("tra&&")
# time.sleep(3)
# log=driver.find_element(By.XPATH,"//button[text()='Login']")
# log.click()
# time.sleep(3)


#space key
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import time
# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://127.0.0.1:8000/user_login/")
# time.sleep(3)
# user=driver.find_element(By.NAME,"email")
# user.clear()
# user.send_keys("tra")
# user.send_keys(Keys.SPACE)
# user.send_keys("@gmail.com")
# time.sleep(3)
# user=driver.find_element(By.NAME,"password")
# user.clear()
# user.send_keys("tra&&")
# time.sleep(3)
# log-driver.find_element(By.XPATH,"//button[text()='Login']")
# log.click()
# time.sleep(3)




#delete key
# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://127.0.0.1:8000/user_login/")
# time.sleep(3)
# user=driver.find_element(By.NAME,"email")
# user.clear()
# user.send_keys("traa@gmail.com")
# for i in range(11):
#     user.send_keys(Keys.ARROW_LEFT)

# user.send_keys(Keys.DELETE)
# time.sleep(3)
# user=driver.find_element(By.NAME,"password")
# user.clear()
# user.send_keys("tra&&")
# time.sleep(3)
# log=driver.find_element(By.XPATH,"//button[text()='Login']")
# log.click()
# time.sleep(3)


# 
#return key
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("http://127.0.0.1:8000/user_login/")
time.sleep(3)
driver.switch_to.active_element.send_keys(Keys.TAB)
driver.switch_to.active_element.send_keys("tra@gmail.com",Keys.TAB)
driver.switch_to.active_element.send_keys("tra&&",Keys.RETURN)
time.sleep(3)
