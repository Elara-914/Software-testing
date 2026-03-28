import time
from selenium import webdriver
from selenium.webdriver.common.by import By
# 创建工具类
class UtilsDriver:
    _driver = None
    # 定义获取浏览器驱动对象的方法
    @classmethod
    def get_driver(cls):
        if cls._driver is None:
            cls._driver = webdriver.Firefox()
            cls._driver.maximize_window()
            cls._driver.implicitly_wait(10)
            cls._driver.get("http://hmshop-test.itheima.net/")
        return cls._driver
    # 定义退出浏览器驱动对象的方法
    @classmethod
    def quit_driver(cls):
        if cls._driver is not None:
            cls.get_driver().quit()
            cls._driver = None
# 定义获取弹出框消息的方法
def get_msg():
    time.sleep(100)
    return UtilsDriver.get_driver().find_element(By.CSS_SELECTOR,
                                                                ".layui-layer-content").text
