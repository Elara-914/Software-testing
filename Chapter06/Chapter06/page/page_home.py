from selenium.webdriver.common.by import By
from base.base_page import BasePage, BaseHandle
# 对象库层 :用于封装定位元素的方法
class PageHome(BasePage):
    def __init__(self):
        #使用super.__init__()重写基类中的init()方法
        super().__init__()
        self.login_btn = By.CSS_SELECTOR, '.red'
    # 获取“登录”按钮元素
    def find_login_btn(self):
        # “登录”按钮
        return self.get_element(self.login_btn)
# 操作层:用于操作对象库中封装的元素
class HandleHome(BaseHandle):
    def __init__(self):
        # 实例化对象库层
        self.home_page = PageHome()
    # 单击“登录”按钮，跳转到登录页面
    def click_login_btn(self):
        self.home_page.find_login_btn().click()
# 业务层：用于封装将一个或多个元素操作组合起来完成一个业务功能的方法
class HomeProxy:
    def __init__(self):
        # 实例化操作层对象
        self.home_handle = HandleHome()
    # 单击“登录”按钮跳转到登录页面
    def go_login_page(self):
        self.home_handle.click_login_btn()
