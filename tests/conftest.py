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