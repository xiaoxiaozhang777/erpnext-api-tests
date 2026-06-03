import pytest
import json
import allure

BASE_URL = "http://erpnext.local:7000"


@allure.epic("ERPNext API 自动化测试")
@allure.feature("报价单模块")
class TestQuotationAPI:
	"""报价单 API 测试"""

	@allure.story("查询报价单列表")
	@allure.title("TC-QUO-001: 查询报价单列表")
	def test_list_quotations(self, api_session):
		"""TC-QUO-001: 查询报价单列表"""
		resp = api_session.get(f"{BASE_URL}/api/resource/Quotation")

		assert resp.status_code == 200
		data = resp.json()
		assert "data" in data
		print(f"\n找到 {len(data['data'])} 个报价单")

	@allure.story("创建报价单")
	@allure.title("TC-QUO-002: 创建基本报价单（1个商品）")
	@allure.severity(allure.severity_level.CRITICAL)
	def test_create_quotation_basic(self, api_session):
		"""TC-QUO-002: 创建基本报价单（1个商品）"""
		data = {
			"quotation_to": "Customer",
			"customer_name": "小强",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "NB-001",
					"qty": 2,
					"rate": 100
				}
			]
		}

		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		print(f"\n创建状态码: {resp.status_code}")
		print(f"错误信息: {resp.json()}")

		assert resp.status_code == 200
		result = resp.json()
		quotation_name = result["data"]["name"]

		# 验证数据
		assert result["data"]["customer_name"] == "小强"
		assert len(result["data"]["items"]) == 1

		# 清理
		api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")

	@allure.story("查询单个报价单")
	@allure.title("TC-QUO-003: 查询单个报价单")
	@allure.severity(allure.severity_level.NORMAL)
	def test_get_single_quotation(self, api_session):
		"""TC-QUO-003: 查询单个报价单"""
		# 先创建
		data = {
			"quotation_to": "Customer",
			"customer_name": "小华",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "NB-100",
					"qty": 1
				}
			]
		}
		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		assert resp.status_code == 200
		quotation_name = resp.json()["data"]["name"]

		# 查询单个
		resp1 = api_session.get(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
		assert resp1.status_code == 200

		# 验证数据
		quotation = resp1.json()["data"]
		assert quotation["name"] == quotation_name
		assert quotation["customer_name"] == "小华"

		# 清理
		api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")

	@allure.story("更新报价单")
	@allure.title("TC-QUO-004: 更新报价单")
	@allure.severity(allure.severity_level.NORMAL)
	def test_update_quotation(self, api_session):
		"""TC-QUO-004: 更新报价单"""
		# 先创建
		data = {
			"quotation_to": "Customer",
			"customer_name": "小明",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "TEST-1A96PJ",
					"qty": 1
				}
			]
		}
		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		assert resp.status_code == 200
		quotation_name = resp.json()["data"]["name"]
				
		# 更新（需要先查询完整数据）
		# 步骤1：查询完整数据
		resp_get = api_session.get(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
		assert resp_get.status_code == 200
		full_data = resp_get.json()["data"]
		
		# 步骤2：修改需要更新的字段
		full_data["transaction_date"] = "2026-07-01"
		
		# 同步更新付款条款的到期日期
		if "payment_schedule" in full_data and len(full_data["payment_schedule"]) > 0:
			full_data["payment_schedule"][0]["due_date"] = "2026-07-01"
		
		# 步骤3：PUT 更新
		resp1 = api_session.put(
			f"{BASE_URL}/api/resource/Quotation/{quotation_name}",
			json=full_data
		)
		print(f"\n更新状态码: {resp1.status_code}")
		print(f"错误信息: {resp1.json()}")
		assert resp1.status_code == 200

		# 查询验证
		resp2 = api_session.get(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
		assert resp2.status_code == 200
		quotation = resp2.json()["data"]
		assert quotation["transaction_date"] == "2026-07-01"

		# 清理
		api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")

	@allure.story("删除报价单")
	@allure.title("TC-QUO-005: 删除报价单")
	@allure.severity(allure.severity_level.CRITICAL)
	def test_delete_quotation(self, api_session):
		"""TC-QUO-005: 删除报价单"""
		# 先创建
		data = {
			"quotation_to": "Customer",
			"customer_name": "小红",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "TEST-23CNSK",
					"qty": 1
				}
			]
		}
		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		assert resp.status_code == 200
		quotation_name = resp.json()["data"]["name"]

		# 删除
		resp1 = api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
		assert resp1.status_code == 202  # ERPNext 删除返回 202

		# 查询验证（应该找不到）
		resp2 = api_session.get(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
		assert resp2.status_code == 404

	@allure.story("创建报价单")
	@allure.title("TC-QUO-006: 创建带多个商品的报价单")
	@allure.severity(allure.severity_level.NORMAL)
	def test_create_quotation_with_multiple_items(self, api_session):
		"""TC-QUO-006: 创建带多个商品的报价单"""
		data = {
			"quotation_to": "Customer",
			"customer_name": "小华",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "NB-001",
					"qty": 2,
					"rate": 100
				},
				{
					"item_code": "TEST-1A96PJ",
					"qty": 1,
					"rate": 200
				}
			]
		}

		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		print(f"\n创建状态码: {resp.status_code}")
		print(f"错误信息: {resp.json()}")

		assert resp.status_code == 200
		result = resp.json()

		# 验证商品数量
		assert len(result["data"]["items"]) == 2

		# 验证商品编码
		items = result["data"]["items"]
		assert items[0]["item_code"] == "NB-001"
		assert items[1]["item_code"] == "TEST-1A96PJ"

		# 清理
		quotation_name = result["data"]["name"]
		api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")

	@allure.story("创建报价单")
	@allure.title("TC-QUO-007: 创建无效报价单（缺少必填字段）")
	@allure.severity(allure.severity_level.MINOR)
	def test_create_quotation_invalid_data(self, api_session):
		"""TC-QUO-007: 创建无效报价单（缺少必填字段）"""
		data = {
			"quotation_to": "Customer",
			# 缺少 customer_name
			"transaction_date": "2026-06-03",
			"order_type": "Sales"
		}

		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		print(f"\n状态码: {resp.status_code}")
		print(f"错误信息: {resp.json()}")

		# 应该失败（417、400 或 500）
		# 500 表示服务器内部错误（缺少客户导致计算失败）
		assert resp.status_code in [400, 417, 500]

	@allure.story("查询报价单列表")
	@allure.title("TC-QUO-008: 按客户筛选报价单")
	@allure.severity(allure.severity_level.NORMAL)
	def test_filter_quotation_by_customer(self, api_session):
		"""TC-QUO-008: 按客户筛选报价单"""
		# 先创建
		data = {
			"quotation_to": "Customer",
			"customer_name": "小明",
			"transaction_date": "2026-06-03",
			"order_type": "Sales",
			"items": [
				{
					"item_code": "NB-100",
					"qty": 1
				}
			]
		}
		resp = api_session.post(f"{BASE_URL}/api/resource/Quotation", json=data)
		assert resp.status_code == 200
		quotation_name = resp.json()["data"]["name"]

		# 按客户筛选
		resp1 = api_session.get(
			f"{BASE_URL}/api/resource/Quotation",
			params={
				"filters": json.dumps([["Quotation", "customer_name", "=", "小明"]])
			}
		)
		assert resp1.status_code == 200

		data = resp1.json()
		assert "data" in data
		assert len(data["data"]) > 0

		# 清理
		api_session.delete(f"{BASE_URL}/api/resource/Quotation/{quotation_name}")
