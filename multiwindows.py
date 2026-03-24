from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver=webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(2)
driver.execute_script("https://www.facebook.com")
time.sleep(2)
driver.execute_script("https://www.wikipedia.org")

time.sleep(3)
windows=driver.window_handles
print("all wind:",windows)
for w in windows:
    driver.switch_to.window(w)
    print("windows title:",driver.title)
    time.sleep(3)

driver.quit()