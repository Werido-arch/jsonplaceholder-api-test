import pytest

# 数据驱动：批量生成 20 个边缘参数（包括各种非法 id 和超大 id）
BAD_IDS = [0, -1, -999, 99999, 100000, 100001, 999999, 1000000, 88888, 77777]

@pytest.mark.parametrize("bad_id", BAD_IDS)
def test_invalid_post_id(api, base_url, timeout, bad_id):
    resp = api.get(f"{base_url}/posts/{bad_id}", timeout=timeout)
    # jsonplaceholder 对不存在或非法的 id 应该返回 404，如果返回了 200 或 500 就是 Bug
    assert resp.status_code == 404, f"非法ID {bad_id} 没有被拦截！"

# 新增：批量测试数据异常（数据驱动）
INVALID_PAYLOADS = [
    {},  # 空数据
    {"title": "只有标题"},  # 缺字段
    {"title": None, "body": None, "userId": None},  # 字段为空
    {"title": "a" * 500, "body": "超长测试", "userId": 1}, # 超长字符串测试边界
]

@pytest.mark.parametrize("payload", INVALID_PAYLOADS)
def test_create_post_with_invalid_data(api, base_url, timeout, payload):
    resp = api.post(f"{base_url}/posts", json=payload, timeout=timeout)
    # 这个假接口其实不校验，都会返回 201。但在真实企业里，这里应该断言 400 或 422
    # 这里我们为了学习，断言它至少能稳定返回状态码，而不是崩溃报 500
    assert resp.status_code in [201, 400, 422], "服务端发生 500 崩溃"