"""Selenium 元素定位示例
演示如何在 ERPNext 中定位和操作页面元素
"""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 配置浏览器选项
def she():
	options = Options()
	options.add_argument("--no-sandbox")
	options.add_argument("--disable-dev-shm-usage")
	options.add_argument("--disable-gpu")
	options.add_experimental_option("detach", True)  # 测试结束后不关闭浏览器

	# 创建浏览器实例（Selenium 4.x 会自动管理驱动）
	driver = webdriver.Chrome(options=options)
	return driver


a1=she()
a1.get("http://erpnext.local:7000")
time.sleep(5)  # 等待5秒，让你有时间观察
print("浏览器保持打开状态...")
# a1.close()  # 注释掉这行，让浏览器保持打开
