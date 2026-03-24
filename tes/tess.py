from selenium import webdriver
from pag.pagg import LoginPage
import time
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:8000/user_login/")
driver.maximize_window()
login = LoginPage(driver)
login.enter_username("le@gmail.com")
login.enter_password("le&&")
login.click_login()
time.sleep(3)
driver.quit()

# from selenium import webdriver
# from pag.pagg import LoginPage
# import time
# driver = webdriver.Chrome()
# driver.get("http://127.0.0.1:8000/login/")
# driver.maximize_window()
# login = LoginPage(driver)
# login.enter_username("tra@gmail.com")
# login.enter_password("tra&&")
# login.click_login()
# time.sleep(3)
# driver.quit()


# from selenium import webdriver
# from pag.pagg import LoginPage
# import time
# driver = webdriver.Chrome()
# driver.get("http://127.0.0.1:8000/admin/login/")
# driver.maximize_window()
# login = LoginPage(driver)
# login.enter_username("shy@gmail.com")
# login.enter_password("shy&&")
# login.click_login()
# time.sleep(3)
# driver.quit()