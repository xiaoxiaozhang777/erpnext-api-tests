
import requests
import os
import random
import string

def _gen_code(prefix="TEST"):
	# prefix 是前缀，默认值为 "TEST"
	suffix = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
	return f"{prefix}-{suffix}"
BASE_URL = "http://erpnext.local:7000"
HEADERS = {"Host": "erpnext.local", "Content-Type": "application/json"}
USER = "Administrator"
PWD = "admin"



class TestSupplierAPI:
	"""ERPNext Supplier API 自动化测试"""
	session = None
	@classmethod
	def setup_class(cls):
		cls.session = requests.Session()  # 创建共享session
		cls.session.headers.update(HEADERS)  # 设置请求头
		resp = cls.session.post(  # 发起登录请求
			f"{BASE_URL}/api/method/login",
			json={"usr": USER, "pwd": PWD},
		)
		assert resp.status_code == 200  # 验证登录成功



	def _create_supplier(self, data: dict, except_status=200):
		resp = self.session.post(
			f"{BASE_URL}/api/resource/Supplier",
			json=data,  # 自动把字典转为 JSON 格式
		)
		assert resp.status_code == except_status
		return resp.status_code,resp.json()

	def _delete_supplier(self, name: str):
		try:
			self.session.delete(f"{BASE_URL}/api/resource/Supplier/{name}")
		except:
			pass

	# ========== 测试用例开始 ==========

	def test_create_supplier_basic(self):
		"""TC-SUPPLIER-001: 创建基本供应商"""
		name = _gen_code("SUPPLIER")
		data = {
			"supplier_name": name,
			"supplier_type": "Company"
		}
		status, result = self._create_supplier(data)
		assert result["data"]["name"] == name
		assert result["data"]["supplier_type"] == "Company"
		self._delete_supplier(name)
	def test_list_suppliers(self):
		resp=self.session.get(f"{BASE_URL}/api/resource/Supplier",
							  params={"limit_page_lenght":5}
							  )
		assert resp.status_code == 200
		data=resp.json()
		assert "data" in data
		assert len(data["data"]) > 0
	def test_update_supplier(self):

		name = _gen_code("UPDATE")
		data = {
			"supplier_name": name,
			"supplier_type": "Company"
		}
		self._create_supplier(data)
		resp = self.session.put(
			f"{BASE_URL}/api/resource/Supplier/{name}",
			json={"supplier_type": "Individual"},
		)
		assert resp.status_code == 200
		resp = self.session.get(f"{BASE_URL}/api/resource/Supplier/{name}")
		supplier = resp.json()["data"]
		assert supplier["supplier_type"] == "Individual"
		self._delete_supplier(name)
	def test_create_supplier_types(self):
		"""TC-SUPPLIER-002: 创建供应商类型"""
		name1 = _gen_code("SUPPLIER")
		self._create_supplier(
			{
				"supplier_name": name1,
				"supplier_type": "Company"
			}
		)
		self._delete_supplier(name1)
		name2 = _gen_code("SUPPLIER")
		self._create_supplier(
			{
				"supplier_name": name2,
				"supplier_type": "Individual"
			}
		)
		self._delete_supplier(name2)
	def test_create_duplicate_supplier(self):
		"""TC-SUPPLIER-003: 创建重复供应商"""
		name = _gen_code("DUPLICATE")
		data = {
			"supplier_name": name,
			"supplier_type": "Company"
		}
		self._create_supplier(data)
		self._create_supplier(data, except_status=409)
		self._delete_supplier(name)






