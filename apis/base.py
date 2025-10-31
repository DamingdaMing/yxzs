import requests

class BaseAPI:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def set_token(self, token):
        self.session.headers["Authorization"] = f"Bearer {token}"

    def get(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.get(url, **kwargs)

    def post(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.post(url, **kwargs)

    def put(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.put(url, **kwargs)

    def delete(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.delete(url, **kwargs)