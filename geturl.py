from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver=webdriver.Chrome()
driver.get('http://127.0.0.1:5500/getlink.html')
time.sleep(3)


link=driver.find_element(By.LINK_TEXT,"create an account")
url=link.get_attribute("href")
print(url)