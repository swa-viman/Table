import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.suiteondemand.com/index.php?module=Accounts&action=index&return_module=Accounts&return_action=DetailView")

time.sleep(19)
driver.quit()