import pytest
import requests
import os

# 从环境变量读取配置，支持 CI/CD
BASE_URL = os.getenv("BASE_URL", "http://erpnext.local:7000")
HEADERS = {"Host": "erpnext.local", "Content-Type": "application/json"}
USER = os.getenv("ERP_USER", "Administrator")
PWD = os.getenv("ERP_PASSWORD", "admin")


@pytest.fixture(scope="session")
def api_session():
	"""创建已登录的 API Session（所有测试共享）"""
	session = requests.Session()
	session.headers.update(HEADERS)

	# 登录
	resp = session.post(
		f"{BASE_URL}/api/method/login",
		json={"usr": USER, "pwd": PWD}
	)
	assert resp.status_code == 200, "登录失败！"

	# 返回登录后的 session
	yield session

	# 测试结束后清理（可选）
	session.close()
