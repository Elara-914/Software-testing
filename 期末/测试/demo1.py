from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 启动浏览器并打开网页
driver = webdriver.Chrome()
driver.get("http://example.com/login")

# 等待登录页面加载
wait = WebDriverWait(driver, 10)
username_input = wait.until(EC.element_to_be_clickable((By.ID, "username")))
password_input = wait.until(EC.element_to_be_clickable((By.ID, "password")))

# 输入用户名和密码
username_input.send_keys("123")
password_input.send_keys("123456")

# 点击登录按钮
login_button = driver.find_element(By.ID, "login-button")
login_button.click()

# 验证登录是否成功（这里假设登录成功后页面标题会改变）
wait.until(EC.title_contains("Logged in"))

# 关闭浏览器
driver.quit()