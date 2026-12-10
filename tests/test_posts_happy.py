def assert_fields(payload, required_fields):
    for name, typ in required_fields.items():
        assert name in payload, f"缺少字段 {name}"
        assert isinstance(payload[name], typ), f"{name} 类型不对，期望 {typ}"

# 1. 基础单查
def test_get_post_by_id(api, base_url, timeout):
    resp = api.get(f"{base_url}/posts/1", timeout=timeout)
    assert resp.status_code == 200
    data = resp.json()
    assert_fields(data, {"userId": int, "id": int, "title": str, "body": str})
    assert data["id"] == 1

# 2. 完整的 CRUD 全链路闭环
def test_full_crud_lifecycle(api, base_url, timeout):
    # [C] 创建一个新帖子
    new_post = {"title": "测试开发实战", "body": "全链路测试", "userId": 99}
    create_resp = api.post(f"{base_url}/posts", json=new_post, timeout=timeout)
    assert create_resp.status_code == 201
    created_data = create_resp.json()
    assert created_data["title"] == "测试开发实战"
    
    # 真实场景下，这里会拿返回的 id 去查库或查询详情，但这假接口不保存数据
    # 所以这里模拟拿到 id 后的下一步断言逻辑
    
    # [U] 更新这个帖子（模拟用 id=1 去更新）
    update_data = {"title": "更新后的标题", "body": "更新后的内容", "userId": 99}
    update_resp = api.put(f"{base_url}/posts/1", json=update_data, timeout=timeout)
    assert update_resp.status_code == 200
    assert update_resp.json()["title"] == "更新后的标题"

    # [D] 删除这个帖子
    delete_resp = api.delete(f"{base_url}/posts/1", timeout=timeout)
    assert delete_resp.status_code == 200