from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driv=webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driv.get("http://127.0.0.1:8000/user_login/")
print("l")
email=driv.find_element(By.NAME,"email")
email.clear()
email.send_keys("tra@gmail.com")
time.sleep(5)

email=driv.find_element(By.NAME,"password")
email.clear()
email.send_keys("Tra&&")
time.sleep(3)

login=driv.find_element(By.XPATH,"//button[text()='Login']")
login.click()
time.sleep(3)

driv.get("http://127.0.0.1:8000/user_dashboard/")
time.sleep(3)

driv.get("http://127.0.0.1:8000/user_programs/")
time.sleep(3)

driv.back()
time.sleep(3)

driv.get("http://127.0.0.1:8000/my-programs/")
time.sleep(3)

driv.back()
time.sleep(3)   

driv.get("http://127.0.0.1:8000/login/")
print("l")
email=driv.find_element(By.NAME,"email")
email.clear()
email.send_keys("le@gmail.com")
time.sleep(3)
email=driv.find_element(By.NAME,"password")
email.clear()
email.send_keys("le&&")
time.sleep(3)
login=driv.find_element(By.XPATH,"//button[text()='Login']")
login.click()
time.sleep(3)   

driv.get("http://127.0.0.1:8000/dashboard/")
time.sleep(3)   

driv.get("http://127.0.0.1:8000/add-event/")
time.sleep(3)   

driv.back()
time.sleep(3)   

driv.get("http://127.0.0.1:8000/add-event/")
time.sleep(3)


driv.back()
time.sleep(3)   

driv.get("http://127.0.0.1:8000/events/")
time.sleep(3)   

driv.back()
time.sleep(3)   

driv.get("http://127.0.0.1:8000/cancel-requests/")
time.sleep(3)

driv.get("http://127.0.0.1:8000/admin/login/")
email=driv.find_element(By.NAME,"email")
email.clear()
email.send_keys("shy@gmail.com")
time.sleep(3)
email=driv.find_element(By.NAME,"password")
email.clear()
email.send_keys("shy&&")
time.sleep(3)
login=driv.find_element(By.XPATH,"//button[text()='login']")
login.click()
time.sleep(3)

driv.get("http://127.0.0.1:8000/admin/dashboard/")
time.sleep(3)

driv.get("http://127.0.0.1:8000/admin/dashboard/")
time.sleep(3)

driv.back()
time.sleep(3)

driv.get("http://127.0.0.1:8000/admin/organizers/")
time.sleep(3)

driv.back()
time.sleep(3)

driv.get("http://127.0.0.1:8000/admin/events/")
time.sleep(3)

