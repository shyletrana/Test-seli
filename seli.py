from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager    
import time

service=Service(ChromeDriverManager().install())
driver=webdriver.Chrome(service=service)
driver.get("http://127.0.0.1:8000/")

html=driver.page_source
with open("page.html","w",encoding="utf-8")as fil:
    fil.write(html)

time.sleep(5)