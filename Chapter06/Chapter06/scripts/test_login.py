from utils import UtilsDriver, get_msg
from page.page_home import HomeProxy
from page.page_login import LoginProxy
# 创建测试类
class TestLogin:
    def setup_class(self):
        # 实例化首页和登录页面的业务对象
        self.home_proxy = HomeProxy()
        self.login_proxy = LoginProxy()
        # 通过首页页面的业务层实现“登录”按钮的跳转功能
        self.home_proxy.go_login_page()
    # 创建方法级别的fixture初始化的操作方法
    def setup(self):
        UtilsDriver.get_driver().refresh()
    # 创建类级别fixture销毁的操作方法
    def teardown_class(self):
        UtilsDriver.quit_driver()
    # 定义测试方法  账号不存在
    def test_login_01(self):
        # 获取提示信息
        self.login_proxy.login("13333777777", "123456", "8888")
        msg = get_msg()
        assert "账号不存在" in msg
    # 定义测试方法  密码错误
    def test_login_02(self):
        self.login_proxy.login("13012345678", "1234567", "8888")
        # 获取提示信息
        msg = get_msg()
        assert "密码错误" in msg
    # 定义测试方法  用户名为空
    def test_login_03(self):
        self.login_proxy.login(" ", "123456", "8888")
        # 获取提示信息
        msg = get_msg()
        assert "用户名不能为空" in msg
