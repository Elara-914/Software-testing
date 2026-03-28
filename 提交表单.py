from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
url = "https://cn.bing.com/"
driver.get(url)

input_box = driver.find_element(By.XPATH, "//input[@id='sb_form_q']")
input_box.send_keys("软件")

input_box.clear()
input_box.send_keys("软件测试")

input_box.submit()