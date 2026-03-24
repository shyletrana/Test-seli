#for user(error_message)
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# driver=webdriver.Chrome()
# driver.get(" http://127.0.0.1:8000/user_login/")

# wait=WebDriverWait(driver,10)
# driver.find_element(By.NAME,"email").send_keys("traa@gmail.com")
# driver.find_element(By.NAME,"password").send_keys("tra&&")
# driver.find_element(By.TAG_NAME,"button").click()
# error=wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"error-message"))).text

# print("Error message:",error)
# assert error=="Invalid credentials" in error
# print("Test passed")


#for organizer(error_message)
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# driver=webdriver.Chrome()
# driver.get("http://127.0.0.1:8000/login/")
# wait=WebDriverWait(driver,10)
# driver.find_element(By.NAME,"email").send_keys("wrong@gmail.com")
# driver.find_element(By.NAME,"password").send_keys("lee&&")
# driver.find_element(By.TAG_NAME,"button").click()
# error=wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"error-message"))).text
# print("Error message:",error)
# assert "Invalid email or password" in error
# print("teat pass")

#for admin(error_message)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/admin/login/")
wait=WebDriverWait(driver,10)
driver.find_element(By.NAME,"email").send_keys("sdfg@gmail.com")
driver.find_element(By.NAME,"password").send_keys("sdfg&")
driver.find_element(By.TAG_NAME,"button").click()
error=wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"error_message"))).text
print("error name",error)
assert "Invalid credentials" in error
print("eg")




#get_attribute
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
drive=driver.find_element(By.NAME,"email")
drive.send_keys("shy@gmail.com")
print(drive.get_attribute("value"))
print(drive.get_attribute("name"))
driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/admin/login/")