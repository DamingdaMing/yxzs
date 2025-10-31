import pytest
import allure
from apis.login import Login
from apis.loc_api import LocAPI
from config.settings import BASE_URL


@allure.feature("小区管理")
class TestCommunity():

    def setup_method(self):
        # 1、登录
        login_api = Login(BASE_URL)
        res = login_api.login(username='1114')
        token = res.json()['data']['refreshToken']
        # 2. 初始化已认证的 community 客户端
        self.community_api = LocAPI(BASE_URL)
        self.community_api.session.headers["Authorization"] = f"Bearer {token}"

    @allure.step('无查询，跳转小区列表')
    @allure.title('带查询，跳转小区列表')
    def test_community_list(self):
        res = self.community_api.community()
        assert res.status_code == 200
        # 该网格员辖区下有67个小区
        assert res.json()['data']['total'] == 67

    @allure.step('根据小区名称查询')
    @allure.title('根据小区名称查询')
    def test_community_list_name(self):
        res = self.community_api.community(name='哈达')
        assert res.status_code == 200
        # 根据小区名称做断言
        assert res.json()['data']['list'][0]['name'] == '哈达雅居小区'

    @allure.step('根据渗透率查询')
    @allure.title('根据渗透率查询')
    def test_community_list_all(self):
        res = self.community_api.community(startAllRate='1', endAllRate='50')
        assert res.status_code == 200
        # # 根据渗透率查询，总数>0且小于67
        assert 0 < res.json()['data']['total'] < 67
        # 遍历结果中的所有数据，并断言每条数据的rate在传参的值范围内
        comlist = res.json()['data']['list']
        for i in range(0, len(comlist)):
            allRate = comlist[i]['allRate']
            assert 1 <= allRate <= 50, f"索引 {i} 的 expPayRate={allRate} 超出范围"

    @allure.step('根据缴费率查询')
    @allure.title('根据缴费率查询')
    def test_community_list_exp(self):
        res = self.community_api.community(startExpPayRate='1', endExpPayRate='50')
        assert res.status_code == 200
        # # 根据渗透率查询，总数>0且小于67
        assert 0 < res.json()['data']['total'] < 67
        # 遍历结果中的所有数据，并断言每条数据的rate在传参的值范围内
        comlist = res.json()['data']['list']
        for i in range(0, len(comlist)):
            expPayRate = comlist[i]['expPayRate']
            assert 1 <= expPayRate <= 50, f"索引 {i} 的 expPayRate={expPayRate} 超出范围"

    @allure.step('根据arpu查询')
    @allure.title('根据arpu查询')
    def test_community_list_exp_arpu(self):
        res = self.community_api.community(startArpu='1', endArpu='50')
        assert res.status_code == 200
        # ceshi
        # # 根据渗透率查询，总数>0且小于67
        assert 0 < res.json()['data']['total'] < 67
        # 遍历结果中的所有数据，并断言每条数据的arpu在传参的值范围内
        comlist = res.json()['data']['list']
        for i in range(0, len(comlist)):
            arpu = comlist[i]['arpu']
            assert 1 <= arpu <= 50, f"索引 {i} 的 arpu={arpu} 超出范围"


if __name__ == '__main__':
    pytest.main(['./loc/test_community.py'])
