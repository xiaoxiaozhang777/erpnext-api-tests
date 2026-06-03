# 自动化测试集成指南

## 📋 概述

本项目使用 **pytest** + **Allure** 进行 API 和 UI 自动化测试，支持通过 **GitHub Actions** 实现持续集成。

---

## 🚀 快速开始

### 本地运行测试

```bash
# 安装依赖
pip install -r requirements.txt
pip install pytest allure-pytest requests

# 运行所有 API 测试
pytest custom_tests/api/ --alluredir=allure-results -v

# 生成并查看 Allure 报告
allure serve allure-results
```

---

##  GitHub Actions 自动测试

### 1. 配置 Secrets

在 GitHub 仓库中设置以下环境变量：

1. 打开仓库 → **Settings** → **Secrets and variables** → **Actions**
2. 点击 **New repository secret**
3. 添加以下 Secrets：

| Secret 名称 | 说明 | 示例值 |
|------------|------|--------|
| `BASE_URL` | ERPNext 服务器地址 | `http://your-domain:7000` |
| `ERP_USER` | 登录用户名 | `Administrator` |
| `ERP_PASSWORD` | 登录密码 | `your_password` |

### 2. 触发方式

工作流文件位于：`.github/workflows/api-automation-tests.yml`

支持以下触发方式：

- ✅ **Push 代码**：推送到 `main` 或 `develop` 分支
- ✅ **Pull Request**：创建 PR 到 `main` 分支
- ✅ **定时任务**：每天凌晨 2:00 (UTC) 自动运行
- ✅ **手动触发**：在 Actions 页面点击 "Run workflow"

### 3. 查看测试结果

1. 打开仓库 → **Actions** 标签
2. 点击最近的工作流运行
3. 查看测试输出和报告

### 4. 下载测试报告

测试完成后，可以在 Actions 页面下载：
- `allure-results` - Allure 原始数据
- `test-results.xml` - JUnit 格式报告

---

##  测试模块清单

### ✅ 已完成模块

| 模块 | 测试文件 | 用例数 | 状态 |
|------|---------|--------|------|
| 用户 (User) | `test_user_api.py` | 7 | ✅ 通过 |
| 供应商 (Supplier) | `test_supplier_api.py` | 6 | ✅ 通过 |
| 报价单 (Quotation) | `test_quotation_api.py` | 8 | ✅ 通过 |

###  待开发模块

- [ ] 客户 (Customer)
- [ ] 商品 (Item)
- [ ] 销售订单 (Sales Order)
- [ ] 采购订单 (Purchase Order)
- [ ] 销售发票 (Sales Invoice)
- [ ] 采购发票 (Purchase Invoice)
- [ ] 付款单 (Payment Entry)
- [ ] 交货单 (Delivery Note)

---

##  本地环境变量配置

如果需要在本地使用不同的配置，可以设置环境变量：

### Windows (PowerShell)

```powershell
$env:BASE_URL = "http://your-server:7000"
$env:ERP_USER = "Administrator"
$env:ERP_PASSWORD = "your_password"

pytest custom_tests/api/ --alluredir=allure-results -v
```

### Linux / macOS

```bash
export BASE_URL="http://your-server:7000"
export ERP_USER="Administrator"
export ERP_PASSWORD="your_password"

pytest custom_tests/api/ --alluredir=allure-results -v
```

---

##  常见问题

### Q: 测试失败怎么办？

1. 查看 GitHub Actions 日志
2. 检查 ERPNext 服务器是否正常运行
3. 确认环境变量配置正确
4. 检查网络连接

### Q: 如何只运行特定测试？

```bash
# 运行报价单模块
pytest custom_tests/api/test_quotation_api.py -v

# 运行特定测试用例
pytest custom_tests/api/test_quotation_api.py::TestQuotationAPI::test_create_quotation_basic -v

# 只运行上次失败的用例
pytest custom_tests/api/ --lf -v
```

### Q: 如何生成 HTML 报告？

```bash
# 生成静态 HTML 报告
allure generate allure-results -o allure-report --clean

# 打开报告
allure open allure-report
```

---

##  最佳实践

1. ✅ **测试数据隔离**：每个测试用例创建独立数据，测试后清理
2. ✅ **使用环境变量**：敏感信息不硬编码在代码中
3. ✅ **定期运行**：通过定时任务确保系统稳定性
4. ✅ **及时修复**：测试失败立即修复，避免累积
5. ✅ **代码审查**：PR 合并前必须通过所有测试

---

##  联系方式

如有问题，请联系测试团队或提交 Issue。
