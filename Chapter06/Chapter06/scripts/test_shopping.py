from utils import UtilsDriver, get_msg
from page.page_home import HomeProxy
from page.page_login import LoginProxy
@allure.title("购物车添加商品")
@pytest.mark.parametrize("goods", read_data("../data/goods.txt"))
def test_cart_add_goods(self, goods):url = "http://hmshop-test.itheima.net/index.php?m=Home&c=Cart&a=add'method = "post"
headers ={"Content-Type":"application/x-www-form-urlencoded"}cookies = common.cookie
logger.info("往购物车添加商品测试用例")
with allure.step("发送请求"):res = api run.api requests(url=url, method=method, headers=headers, cookies=cookies, data=goods)with allure.step("判断返回数据"):
logger.info("返回数据为:{}".format(res.json()))
assert res.json().get('status')== 1