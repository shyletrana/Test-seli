from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/windows")
parent=driver.current_window_handle
print("parent window:",parent)
driver.find_element(By.LINK_TEXT,"Click Here").click()
time.sleep(3)
windows=driver.window_handles
print("All Windows:",windows)
for w in windows:
    if w!=parent:
        driver.switch_to.window(w)
print("child window tit:",driver.title)
time.sleep(3)
