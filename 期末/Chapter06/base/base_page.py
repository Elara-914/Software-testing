from selenium.webdriver.support.wait import WebDriverWait
from utils import UtilsDriver
# 创建对象库层的基类
class BasePage:
    def __init__(self):
        self.driver = UtilsDriver.get_driver()
    # 定义获取元素对象的方法，location是元素定位的值
    def get_element(self, location):
      # WebDriverWait()方法中的参数10表示等待时间为10秒，参数1表示轮循元素等待的时间间隔为1秒
        wait = WebDriverWait(self.driver, 10, 1)
        # 获取一个元素对象
        element = wait.until(lambda x: x.find_element(*location))
        return element
# 创建操作层的基类
class BaseHandle:
    # 定义元素的输入操作方法
    def input_text(self, element, text):
        """
        :param element:表示元素的对象
        :param text: 表示要输入的内容
        :return:
        """
        element.clear()
        element.send_keys(text)
