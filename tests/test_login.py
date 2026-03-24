from selenium import webdriver
from login_pages import LoginPage
import time
driver=webdriver.Chrome()
driver.get("http://127.0.0.1:5500/pom.html")
driver.maximize_window()
login=LoginPage(driver)
login.enter_username("admin")
login.enter_password("1234")
login.click_login()
time.sleep(3)