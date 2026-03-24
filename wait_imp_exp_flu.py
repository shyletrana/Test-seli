from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
driver=webdriver.Chrome()


#Implicit wait
# driver.implicitly_wait(10)
# driver.get("http://127.0.0.1:8000/user_login/")
# element=driver.find_element(By.NAME,"elmail")
# element.send_keys("tra@gmail.com")


#Explicit wait
driver.get("http://127.0.0.1:8000/user_login/")
wait=WebDriverWait(driver,10)
# username=wait.until(EC.presence_of_element_located((By.NAME,"email")))
# username.send_keys("tra@gmail.com")
# print("username found")
# username=wait.until(EC.presence_of_element_located((By.NAME,"password")))
# username.send_keys("tra&&")
# print("password found")

# element=wait.until(EC.presence_of_element_located((By.NAME,"email")))
# element.send_keys("traa@gmail.com")
# element=wait.until(EC.presence_of_element_located((By.NAME,"password")))
# element.send_keys("tra&&")

# login_btn=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[text()='Login']")))
# login_btn.click()


#Fluent wait
wait=WebDriverWait(driver,20,poll_frequency=2,ignored_exceptions=[NoSuchElementException])
element=wait.until(lambda x: x.find_element(By.NAME,"email"))
element.send_keys("tra@gmail.com")