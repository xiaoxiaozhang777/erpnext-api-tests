import requests

BASE_URL = "http://erpnext.local:7000"
HEADERS = {"Host": "erpnext.local", "Content-Type": "application/json"}

# 先登录获取 Session
session = requests.Session()#以维持会话状态，如Cookie
login_resp = session.post(
    f"{BASE_URL}/api/method/login",
    json={"usr": "Administrator", "pwd": "admin"},
    headers=HEADERS,
)
print(f"登录状态码: {login_resp.status_code}")

# 创建客户
res = session.post(
    f"{BASE_URL}/api/resource/Customer",
    json={
        "customer_name": "测试客户",
        "customer_type": "Company"
    },
    headers=HEADERS,
)

print(f"\n创建客户状态码: {res.status_code}")
print(f"响应内容: {res.text}")

if res.status_code == 200:
    data = res.json()
    print(f"\n✅ 客户创建成功！")
    print(f"客户名称: {data.get('data', {}).get('name')}")
else:
    print(f"\n❌ 客户创建失败")
