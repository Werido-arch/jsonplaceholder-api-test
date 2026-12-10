def test_get_nonexistent_post(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts/99999", timeout=timeout)
    assert resp.status_code == 404
def test_out_of_bounds_pagination(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts?_page=9999&_limit=10", timeout=timeout)
    assert resp.status_code == 200
    assert len(resp.json()) == 0, "超出范围的页数应该返回空列表"