def add(x, y):
    return x + y
def setup_module():
    print("模块级别：模块运行前运行1次setup_module()方法")
def teardown_module():
    print("模块级别：模块运行后运行1次teardown_module()方法")
def setup_function():
    print("函数级别：函数运行前运行1次setup_function()方法")
def teardown_function():
    print("函数级别：函数运行后运行1次teardown_function()方法")
def test_add01():
    print("测试函数1")
    assert add(5, 6) == 11
class TestFixture:
    @classmethod
    def setup_class(cls):
        print("类级别：类运行前运行1次setup_class()方法")
    @classmethod
    def teardown_class(cls):
        print("类级别：类运行后运行1次teardown_class()方法")
    def setup_method(self):
        print("方法级别：方法运行前运行1次setup_method()方法")
    def teardown_method(self):
        print("方法级别：方法运行后运行1次teardown_method()方法")
    def test_add02(self):
        print("测试方法1")
        assert add(3, 4) == 7
