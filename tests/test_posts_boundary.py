import pytest

@pytest.mark.parametrize("bad_id", [0, -1, 999999])
def test_invalid_post_id(api, base_url, timeout, bad_id):
    resp = api.get(f"{base_url}/posts/{bad_id}", timeout=timeout)
    # jsonplaceholder 对不存在的 id 返回 404，id=0/-1 也是 404
    assert resp.status_code == 404