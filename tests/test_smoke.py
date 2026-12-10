def test_smoke_service_alive(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts/1", timeout=timeout)
    assert resp.status_code == 200