from apis.base import BaseAPI

class Login(BaseAPI):
    def __init__(self, base_url):
        super().__init__(base_url)

    def login(self, **kwargs):

        interface = '/admin-api/system/auth/login'

        data = {
            'tenantName': kwargs.get('tenantName','芋道源码'),
            'username': kwargs.get('username'),
            'password': kwargs.get('password', '123456'),
            'rememberMe': kwargs.get('rememberMe', True)
        }

        return self.post(interface, json=data)