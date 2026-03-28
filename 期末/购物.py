'shoping_cart.py'
# 添加商品置购物车

# 成功导入第三方包
from selenium import webdriver
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# 选择浏览器
db = webdriver.Chrome()

# 打开网站的网址
db.get('http://www.testingedu.com.cn:8000/Home/User/index.html')

# 页面最大
db.maximize_window()

input = db.find_element(By.ID, 'username')
input.send_keys('13800138006')
password = db.find_element(By.ID, 'password')
password.send_keys('123456')
input3 = db.find_element(By.ID, 'verify_code')
input3.send_keys('1234')

# 尝试登录
login_button = db.find_element(By.NAME, 'sbtbutton')
login_button.click()

# 等待一段时间，让页面加载
time.sleep(3)

# # 检查是否登录成功
# try:
#     # 假设登录成功后页面上会有一个id为'welcome_message'的元素
#     welcome_message = WebDriverWait(db, 10).until(
#         EC.presence_of_element_located((By.ID, 'welcome_message'))
#     )
#     print("登录成功")
# except TimeoutException:
#     # 如果没有找到表示登录成功的元素，则尝试重新登录两次
#     for i in range(2):
#         print(f"登录失败，尝试重新登录（第{i + 1}次）")
#         # 清除表单中的信息（可选）
#         input.clear()
#         password.clear()
#         input3.clear()
#
#         # 重新填写表单并尝试登录
#         input.send_keys('13800138006')
#         password.send_keys('123456')
#         input3.send_keys('1234')
#         login_button.click()
#
#         # 再次等待一段时间并检查是否登录成功
#         time.sleep(3)
#         try:
#             welcome_message = WebDriverWait(db, 10).until(
#                 EC.presence_of_element_located((By.ID, 'welcome_message'))
#             )
#             print("登录成功")
#             break  # 如果登录成功，则跳出循环
#         except TimeoutException:
#             continue  # 如果登录失败，则继续下一次循环
#     else:
#         # 如果两次重试都失败，则打印错误信息
#         print("登录失败，超过重试次数")
db.find_element(By.NAME, 'sbtbutton').click()
input4 = db.find_element(By.NAME, 'sbtbutton')
input4.click()
time.sleep(3)

# shouye = db.find_element_by_css_selector('list-style: none outside none;')
index = db.find_element(By.LINK_TEXT, "首页").click()

shouye = db.find_element(By.XPATH, "//*[@id='navitems']/li[1]/a")
shouye.click()

emp0 = db.find_element(By.LINK_TEXT, '全部商品分类').click()
# time.sleep(3)
emp1 = db.find_element(By.LINK_TEXT, '服装服饰').click()
# time.sleep(3)
emp2 = db.find_element(By.LINK_TEXT, '女装').click()

time.sleep(3)
emp3 = db.find_element(By.LINK_TEXT, '婚纱').click()
time.sleep(3)

# 点击商品图片
emp4 = db.find_element(By.XPATH, "/html/body/div[4]/div/div[2]/div[2]/ul/li/div/div[1]/a/img").click()

# 点击购物车
# time.sleep(3)
emp5 = db.find_element(By.XPATH, "//*[@id='join_cart']") .click()

