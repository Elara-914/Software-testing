'shoping_cart.py'
# 添加商品置购物车

# 成功导入第三方包
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

# 选择浏览器
db = webdriver.Chrome()

# 打开网站的网址
db.get('http://www.testingedu.com.cn:8000/Home/User/index.html')

# 页面最大
db.maximize_window()

input = db.find_element(By.ID, 'username')
input.send_keys('13800138006')
input2 = db.find_element(By.ID, 'password')
input2.send_keys('123456')
input3 = db.find_element(By.ID, 'verify_code')
input3.send_keys('1234')

# 登陆
db.find_element(By.NAME, 'sbtbutton').click()
input4 = db.find_element(By.NAME, 'sbtbutton')
input4.click()
time.sleep(3)

# shouye = db.find_element_by_css_selector('list-style: none outside none;')
index = db.find_element(By.LINK_TEXT, "首页").click()

shouye=db.find_element(By.XPATH, "//*[@id='navitems']/li[1]/a")
shouye.click()

# emp = db.find_element_by_link_text('艺术鲜花').click()
# emp1 = db.find_element_by_link_text('永生花').click()

emp0 = db.find_element(By.LINK_TEXT, '全部商品分类').click()
# time.sleep(3)
emp = db.find_element(By.LINK_TEXT, '手机数码').click()
# time.sleep(3)
emp4 = db.find_element(By.LINK_TEXT, '手机').click()

time.sleep(3)
# emp1 = db.find_element(By.LINK_TEXT, '').click()
# time.sleep(3)

# 点击商品图片
emp3 = db.find_element(By.XPATH, "/html/body/div[4]/div/div[2]/div[2]/ul/li/div/div[1]/a/img").click()
time.sleep(3)

# 点击购物车
# time.sleep(3)
emp2 = db.find_element(By.XPATH, "//*[@id='join_cart']") .click()