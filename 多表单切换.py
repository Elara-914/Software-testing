from time import sleep
from selenium.webdriver.common.by import By
from selenium import webdriver
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("D:\DEMO\Chapter03\TestProject/frameswitch.html")
first_iframe = driver.find_element(By.ID, "idframe1")
driver.switch_to.frame(first_iframe)
driver.find_element(By.ID, "AuserA").send_keys("admin")
sleep(2)
driver.switch_to.default_content()
second_iframe = driver.find_element(By.ID, "idframe2")
driver.switch_to.frame(second_iframe)
driver.find_element(By.ID, "BuserA").send_keys("admin")
sleep(2)
driver.quit()