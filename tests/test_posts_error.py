def test_get_nonexistent_post(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts/99999", timeout=timeout)
    assert resp.status_code == 404