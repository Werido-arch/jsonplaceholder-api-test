import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 30

@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    # 模拟企业级鉴权：假设我们已经登录拿到了 Token
    token = "fake_enterprise_token_123456"
    s.headers.update({
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}" # 这里增加了鉴权请求头
    })
    yield s
    s.close()

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def timeout():
    return TIMEOUT

def assert_fields(payload, required_fields):
    for name, typ in required_fields.items():
        assert name in payload, f"缺少字段 {name}"
        assert isinstance(payload[name], typ), f"{name} 类型不对，期望 {typ}"
import random
import string

@pytest.fixture
def data_factory():
    # 模拟一个可以自动生成随机测试数据的工厂类
    def generate_post(user_id=None):
        return {
            "title": "".join(random.choices(string.ascii_letters, k=10)),
            "body": "Auto-generated body for testing",
            "userId": user_id if user_id else random.randint(1, 10)
        }
    return generate_post