def assert_fields(payload, required_fields):
    for name, typ in required_fields.items():
        assert name in payload, f"缺少字段 {name}"
        assert isinstance(payload[name], typ), f"{name} 类型不对，期望 {typ}"

def test_get_post_by_id(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts/1", timeout=timeout)
    assert resp.status_code == 200
    data = resp.json()
    assert_fields(data, {"userId": int, "id": int, "title": str, "body": str})
    assert data["id"] == 1
    assert data["userId"] == 1