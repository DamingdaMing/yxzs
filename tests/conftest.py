import pytest
from apis.login import Login
from config.settings import BASE_URL

@pytest.fixture(scope='session')
def auth_api():
    return Login(BASE_URL)