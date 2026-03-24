from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver=webdriver.Chrome()
driver.get("http://127.0.0.1:5500/alert.html")
wait=WebDriverWait(driver,10)
# driver.find_element(By.ID,"alertBtn").click()
# alert=wait.until(EC.alert_is_present())
# time.sleep(3)
# print(alert.text)
# time.sleep(3)
# alert.send_keys("hjk")
# alert.accept()

driver.find_element(By.XPATH,"//button[text()='Click']").click()
try:
 alert=wait.until(EC.alert_is_present())
 print("Alert says:",alert.text)
 alert.accept()
 print("alert success")
except:
 print("No alert")
 driver.quit()