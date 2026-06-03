import requests
import random
import string

BASE_URL = "http://erpnext.local:7000"
HEADERS = {"Host": "erpnext.local", "Content-Type": "application/json"}
USER = "Administrator"
PWD = "admin"

def _gen_email(prefix="USER"):
	"""生成唯一邮箱"""
	suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
	return f"{prefix.lower()}-{suffix}@example.com"


class TestUserAPI:
	# 所有测试方法都可以访问同一个 session
	session=None
	@classmethod
	def setup_class(cls):
		cls.session = requests.Session()
		cls.session.headers.update(HEADERS)
		resp=cls.session.post(f"{BASE_URL}/api/method/login",
							  json={"usr": USER, "pwd": PWD}
							  )
		assert resp.status_code == 200  # 验证登录成功

	def test_create_user(self):
		"""TC-USER-001: 创建基本用户"""
		email = _gen_email()
		data={
			"email": email,
			"first_name": "Test1",
			"role_profile_name": "博主",
		}
		resp=self.session.post(f"{BASE_URL}/api/resource/User",json=data)
		print(f"\n状态码: {resp.status_code}")
		print(f"错误信息: {resp.json()}")

		assert resp.status_code == 200
		assert resp.json()["data"]["email"] == email
		assert resp.json()["data"]["role_profile_name"] == "博主"


		self._delete_user(email)

	def test_list_user(self):

		resp=self.session.get(f"{BASE_URL}/api/resource/User")
		assert resp.status_code == 200
		data=resp.json()
		assert "data" in data
		assert len(data["data"]) > 0

	def test_list1_user(self):
		email = _gen_email()

		# ← 补充：先创建用户
		data = {
			"email": email,
			"first_name": "Test",
			"new_password": "123456",
			"send_welcome_email": 0
		}
		email=_gen_email()
		resp=self.session.get(f"{BASE_URL}/api/resource/User",json=data)
		assert resp.status_code == 200
		data=resp.json()
		assert "data" in data
		assert len(data["data"]) > 0
	def test_update_user(self):
		email=_gen_email()
		data={
			"email": email,
			"first_name": "Test",
			"new_password": "Test@12345 ",
			"send_welcome_email": 0
		}
		resp=self.session.post(f"{BASE_URL}/api/resource/User",json=data)
		# ← 添加这两行打印错误信息
		print(f"\n状态码: {resp.status_code}")
		print(f"错误信息: {resp.json()}")

		assert resp.status_code == 200

		resp1=self.session.put(f"{BASE_URL}/api/resource/User/{email}",
							   json={"first_name": "pencil"}
							   )
		assert resp1.status_code == 200
		resp2=self.session.get(f"{BASE_URL}/api/resource/User/{email}")
		user=resp2.json()["data"]
		assert user["first_name"] == "pencil"
		assert user["email"] == email
		self._delete_user(email)
	def test_cfu_user(self):
		email=_gen_email()
		data={
			"email": email,
			"first_name": "Test",
			"role_profile_name": "博主",
		}
		resp=self.session.post(f"{BASE_URL}/api/resource/User",json=data)
		assert resp.status_code == 200
		resp1=self.session.post(f"{BASE_URL}/api/resource/User",json=data)

		assert resp1.status_code == 409
		self._delete_user(email)
	def test_enable_user(self):
		email = _gen_email()
		data = {
			"email": email,
			"first_name": "Test",
			"enabled": 1,  # ← 1=启用，0=禁用
			"send_welcome_email": 0
		}
		resp = self.session.post(f"{BASE_URL}/api/resource/User", json=data)
		assert resp.status_code == 200
		resp1 = self.session.put(
			f"{BASE_URL}/api/resource/User/{email}",
			json={"enabled": 0}  # ← 改成禁用
		)
		assert resp1.status_code == 200
		resp2 = self.session.get(f"{BASE_URL}/api/resource/User/{email}")
		user = resp2.json()["data"]
		assert user["enabled"] == 0
		self._delete_user(email)



	def _delete_user(self, email: str):
		"""删除用户辅助方法（清理测试数据）"""
		try:
			self.session.delete(f"{BASE_URL}/api/resource/User/{email}")
		except:
			pass
