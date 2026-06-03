"""
ERPNext Login API 自动化测试
使用 requests 库测试 Frappe REST API 登录接口

运行: python -m pytest custom_tests/api/test_login_api.py -v
"""

import requests #用来发 HTTP 请求的库（就像浏览器一样跟服务器说话）
import os #操作系统相关功能，这里用来读取环境变量

# 从环境变量读取配置，如果未设置则使用默认值
BASE_URL = os.getenv("ERP_BASE_URL", "http://localhost:7000")
HEADERS = {"Host": "erpnext.local", "Content-Type": "application/json"}
VALID_USER = "Administrator"
VALID_PWD = os.getenv("ERP_ADMIN_PASSWORD", "admin")


def _get_sid(cookies):
    """从 requests cookie jar 中提取 sid"""
    for cookie in cookies:
        if cookie.name == "sid":
            return cookie.value
    return None
#这个函数干嘛的？ 登录后，服务器会返回一个 sid（session ID），
# 就像您的"身份证"。这个函数用来从 Cookie 中把这个"身份证"找出来。

class TestLoginAPI:
    """登录接口测试"""

    def test_login_success(self):
        """TC-API-LOGIN-001: 正确凭据登录成功"""
        resp = requests.post(
            f"{BASE_URL}/api/method/login",
            json={"usr": VALID_USER, "pwd": VALID_PWD},
            headers=HEADERS,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["message"] == "Logged In"
        assert "home_page" in data
        assert data["full_name"] == "Administrator"
        # 验证返回了 session cookie
        sid = _get_sid(resp.cookies)
        assert sid is not None, "未返回 session cookie"

    def test_login_wrong_password(self):
        """TC-API-LOGIN-002: 错误密码返回 403"""
        resp = requests.post(
            f"{BASE_URL}/api/method/login",
            json={"usr": VALID_USER, "pwd": "wrong_password_123"},
            headers=HEADERS,
        )
        assert resp.status_code == 401
        data = resp.json()
        assert data["exc_type"] == "AuthenticationError"
        assert "Invalid login credentials" in data["message"]

    def test_login_nonexistent_user(self):
        """TC-API-LOGIN-003: 不存在的用户"""
        resp = requests.post(
            f"{BASE_URL}/api/method/login",
            json={"usr": "nonexistent_user@test.com", "pwd": "pass123"},
            headers=HEADERS,
        )
        assert resp.status_code == 401
        data = resp.json()
        assert data["exc_type"] == "AuthenticationError"

    def test_login_empty_credentials(self):
        """TC-API-LOGIN-004: 空用户名+空密码"""
        resp = requests.post(
            f"{BASE_URL}/api/method/login",
            json={"usr": "", "pwd": ""},
            headers=HEADERS,
        )
        assert resp.status_code in (401, 400)

    def test_authenticated_resource_access(self):
        """TC-API-LOGIN-005: 登录后可以访问受保护资源"""
        # 先登录获取 cookie
        session = requests.Session()
        login_resp = session.post(
            f"{BASE_URL}/api/method/login",
            json={"usr": VALID_USER, "pwd": VALID_PWD},
            headers=HEADERS,
        )
        assert login_resp.status_code == 200

        # 用同一个 session 访问资源
        resp = session.get(
            f"{BASE_URL}/api/resource/User?limit_page_length=2",
            headers={"Host": "erpnext.local"},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "data" in data
        assert len(data["data"]) > 0

    def test_unauthorized_resource_access(self):
        """TC-API-LOGIN-006: 未登录访问受保护资源返回 403"""
        resp = requests.get(
            f"{BASE_URL}/api/resource/User",
            headers={"Host": "erpnext.local"},
        )
        assert resp.status_code == 403

    def test_ping_without_login(self):
        """TC-API-LOGIN-007: 公开接口无需登录"""
        resp = requests.get(
            f"{BASE_URL}/api/method/frappe.ping",
            headers={"Host": "erpnext.local"},
        )
        assert resp.status_code == 200
        assert resp.json()["message"] == "pong"
