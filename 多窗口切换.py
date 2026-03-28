from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.jd.com")
driver.maximize_window()
handle1 = driver.current_window_handle
print("输出当前窗口的句柄：", handle1)
driver.find_element(By.PARTIAL_LINK_TEXT, "京东超市").click()
handle2 = driver.window_handles
print("输出所有窗口的句柄：", handle2)
sleep(3)
driver.switch_to.window(handle2[0])