from selenium import webdriver
from selenium.webdriver.common.by import By
# WobDriver实对余。电使用chrome港量器型
driver = webdriver.Chrome()
# WebDriver 对系的get方法可整器打开
url = "http://bbs.itheima.com/?jingjiaczpz-PC=-1"
driver.get(url)
# 建位元卖华调用getattribute()方
post_button = driver.find_element(By.XPATH, "//*[@id='portal_block_417_content']/"
                                            "div/div/a[1]")
print(post_button.get_attribute("title"))