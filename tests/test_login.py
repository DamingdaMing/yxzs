
import pytest
import allure

wgyname = '1114'
zzname = '1110'


class TestLogin():

    @pytest.mark.changyiming
    @allure.step('网格员登录')
    @allure.title('网格员登录成功')
    def test_wgylogin_success(self, auth_api):
        res = auth_api.login(username=wgyname)
        resjson = res.json()
        assert res.status_code == 200
        assert resjson['data']['userId'] == 8386
        assert resjson['code'] == 0

    @pytest.mark.changyiming
    @allure.step('站长登录')
    @allure.title('站长登录成功')
    def test_zzlogin_success(self, auth_api):
        res = auth_api.login(username=zzname)
        resjson = res.json()
        assert res.status_code == 200
        assert resjson['code'] == 0

    @pytest.mark.changyiming
    def test_login_fail(self, auth_api):
        res = auth_api.login(username='12345678')
        resjson = res.json()
        assert resjson['msg'] == '登录失败，账号密码不正确'



if __name__ == '__main__':
    pytest.main(['./test_login.py'])