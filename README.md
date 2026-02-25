# Coding Skill

一个基于计划驱动的开发技能包，确保每个项目都经过详细的规划、评审、实施和测试流程。

## 🎯 概述

Coding Skill 是一个完整的开发流程管理工具包，它强制实施一系列最佳实践，确保代码质量、可维护性和可重复性。核心原则是：**先计划，后执行**。

## 📦 功能特性

### ✅ 强制前提条件
1. **虚拟环境隔离**：所有代码必须在项目对应的虚拟环境中运行
2. **真实权限测试**：禁止使用mock，必须使用真实测试账号
3. **Git版本控制**：每个功能完成后必须提交，标注版本和改动说明
4. **Plan层级管理**：plan.md支持版本控制和回退

### ✅ 完整工具集
- **环境检查工具**：验证虚拟环境和测试账号配置
- **Git提交工具**：规范化的Git提交和版本管理
- **Plan版本管理**：Plan.md的层级存储和版本控制
- **测试账号示例**：正确的权限测试方法演示
- **完整示例项目**：展示所有功能的实际应用

### ✅ 标准化流程
- 需求 → 计划 → 批准 → 实施 → 测试 → 提交 → 验收
- 支持多轮沟通和计划调整
- 完整的文档和记忆管理
- 版本回退和变更追踪

## 🚀 快速开始

### 安装
```bash
# 克隆或复制到你的工具目录
cp -r coding-skill /path/to/your/tools/
```

### 使用流程
1. **创建新项目计划**
   ```bash
   cd /path/to/your/project
   cp /path/to/tools/coding-skill/plan_template.md plan.md
   # 编辑plan.md，与用户沟通确认
   ```

2. **设置开发环境**
   ```bash
   # 运行环境检查
   python /path/to/tools/coding-skill/env_check.py
   
   # 创建虚拟环境
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\Scripts\activate   # Windows
   ```

3. **初始化项目结构**
   ```bash
   # 初始化Git
   git init
   
   # 设置Plan目录
   python /path/to/tools/coding-skill/plan_manager.py --init
   ```

4. **开始开发**
   ```bash
   # 创建功能分支
   git checkout -b feature/F-1.1
   
   # 实现功能...
   
   # 提交功能
   python /path/to/tools/coding-skill/git_tools.py \
     --feature F-1.1 \
     --name "功能名称" \
     --changes "变更描述"
   ```

## 📁 文件结构

```
coding-skill/
├── README.md                    # 本文档
├── SKILL.md                     # 完整技能说明
├── plan_template.md             # Plan.md模板
├── QUICK_GUIDE.md               # 快速使用指南
├── env_check.py                 # 环境检查工具
├── test_account_example.py      # 测试账号使用示例
├── git_tools.py                 # Git版本控制工具
├── plan_manager.py              # Plan版本管理器
└── full_example.py              # 完整示例项目
```

## 🔧 工具详解

### 1. 环境检查工具 (`env_check.py`)
验证开发环境是否符合要求：
- 检查虚拟环境是否正确配置
- 验证测试账号环境变量
- 检查项目依赖和结构

```bash
python env_check.py
```

### 2. Git提交工具 (`git_tools.py`)
规范化的Git提交管理：
- 自动生成规范的提交信息
- 功能分支创建和合并
- 提交记录保存

```python
from git_tools import GitCommitManager

manager = GitCommitManager(".")
manager.commit_feature(
    feature_id="F-1.1",
    feature_name="用户登录功能",
    changes=["添加登录API", "实现JWT验证"],
    test_result="✅ 通过",
    version="v0.1.0"
)
```

### 3. Plan版本管理器 (`plan_manager.py`)
Plan.md的层级存储和版本控制：
- 版本创建和更新
- 变更记录保存
- 版本回退功能

```python
from plan_manager import PlanManager

manager = PlanManager(".")
# 创建新版本
manager.create_new_version(
    new_content="新版Plan内容",
    new_version="1.1.0",
    change_reason="新增功能",
    changes=["添加F-2.1功能"],
    affected_features=["F-2.1"]
)

# 回退到之前版本
manager.revert_to_version("1.0.0", "需要重新设计")
```

### 4. 测试账号示例 (`test_account_example.py`)
展示正确的权限测试方法：
- 使用真实测试账号进行权限验证
- 错误示例（使用mock，禁止！）
- 完整的测试流程

```python
from test_account_example import TestAccountManager

manager = TestAccountManager()
manager.login()  # 使用testuser/testpassword123登录
manager.test_permission("/api/protected")
```

### 5. 完整示例 (`full_example.py`)
展示所有功能的实际应用：
- 完整的项目创建流程
- Git和Plan版本控制演示
- 虚拟环境和测试账号配置

```bash
python full_example.py
```

## ⚠️ 强制前提条件详解

### 前提1: 虚拟环境要求
**所有代码必须在项目对应的虚拟环境中运行：**
```bash
# Python项目
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Node.js项目
npm install
```

### 前提2: 真实权限测试
**必须使用真实测试账号，禁止mock：**
```yaml
# 测试账号信息（固定，不再询问）
test_account:
  username: "testuser"
  password: "testpassword123"
  email: "testuser@example.com"
```

### 前提3: Git版本控制
**每个功能实现后必须提交：**
```bash
git commit -m "feat(F-1.1): 实现用户登录功能

- 添加用户登录API端点
- 实现JWT token生成和验证
- 测试账号: testuser/testpassword123

版本: v0.1.0
功能ID: F-1.1
测试结果: ✅ 通过"
```

### 前提4: Plan层级管理
**plan.md需要版本控制和回退支持：**
```
项目目录/
├── plan/
│   ├── current -> versions/plan_v1.1.0.md
│   ├── versions/
│   │   ├── plan_v1.0.0.md
│   │   └── plan_v1.1.0.md
│   └── changes/
│       └── change_20260224_v1.1.0.md
```

## 📋 Plan.md模板使用

### 创建新计划
```bash
# 1. 复制模板
cp plan_template.md plan.md

# 2. 替换变量
# {{project_name}} → 实际项目名称
# {{date}} → 当前日期
# {{user_name}} → 用户名称

# 3. 填充内容
# - 项目概述
# - 功能拆解
# - 技术方案
# - 实施计划
```

### 功能拆解示例
```markdown
#### 功能1.1: 用户登录
- **ID**: F-1.1
- **描述**: 用户通过邮箱和密码登录系统
- **输入**: email, password
- **输出**: JWT token
- **测试用例**:
  - TC-1.1.1: 正确邮箱密码登录成功
  - TC-1.1.2: 错误密码登录失败
- **依赖**: 无
- **预估工时**: 4小时
- **优先级**: P0
```

## 🔄 工作流程

### 标准开发流程
```
收到新需求
    ↓
创建plan.md草案
    ↓
多轮沟通确认
    ↓
用户批准plan.md
    ↓
设置虚拟环境，配置测试账号
    ↓
初始化Git，创建Plan目录
    ↓
按计划实施功能（每个功能单独测试）
    ↓
使用真实测试账号进行权限测试
    ↓
Git提交功能，标注版本
    ↓
更新Plan版本，记录变更
    ↓
用户最终验收
```

### 版本回退流程
```
发现需要调整方案
    ↓
回退到之前的Plan版本
    ↓
记录回退原因
    ↓
重新设计功能
    ↓
创建新的Plan版本
    ↓
继续实施
```

## 🧪 测试策略

### 单元测试
- 必须在虚拟环境中运行
- 覆盖率目标 > 80%
- 禁止mock权限函数

### 集成测试
- 使用真实测试账号
- 测试API端点和数据库操作
- 验证模块协作

### 权限测试
```python
# 正确的权限测试
def test_user_login():
    # 使用真实测试账号登录
    response = login(username="testuser", password="testpassword123")
    assert response.status_code == 200

# 错误的做法（禁止！）
# @patch('auth.check_permission', return_value=True)  # ❌ 禁止mock权限
```

## 📊 成功指标

### 技术指标
- ✅ 代码质量：无严重bug，测试通过率100%
- ✅ 性能：API响应时间P95 < 100ms
- ✅ 可靠性：系统可用性 > 99.9%
- ✅ 安全性：通过安全扫描，无高危漏洞

### 流程指标
- ✅ 计划完整性：所有功能都有详细设计
- ✅ 沟通效率：问题及时解决，不堆积
- ✅ 实施顺利：按计划完成，少返工
- ✅ 文档完整：代码和文档同步更新

## 🚨 常见问题

### Q: 如何判断功能拆解是否足够细？
A: 如果一个功能需要超过8小时开发，应该进一步拆解。

### Q: 用户需求不明确怎么办？
A: 提出具体问题，给出选项，让用户选择。

### Q: 实施过程中发现计划有问题？
A: 立即与用户沟通，调整计划，更新记忆。

### Q: 测试发现bug如何处理？
A: 记录bug，修复后重新测试，更新测试结果。

### Q: 如何回退到之前的版本？
A: 使用plan_manager.py的revert_to_version方法。

## 📝 配置说明

### 测试账号配置
在项目的`.env`文件中添加：
```bash
TEST_USERNAME=testuser
TEST_PASSWORD=testpassword123
TEST_EMAIL=testuser@example.com
```

### Git配置
在项目的`.gitignore`中添加：
```bash
# Virtual Environment
venv/
.env

# Plan当前版本软链接
plan/current
```

### Plan目录配置
运行以下命令自动创建：
```bash
python plan_manager.py --init
```

## 🔗 相关资源

### 模板变量
- `{{project_name}}`: 项目名称
- `{{date}}`: 当前日期 (YYYY-MM-DD)
- `{{user_name}}`: 用户名称
- `{{author}}`: 计划创建者

### 环境变量
- `TEST_USERNAME`: 测试用户名
- `TEST_PASSWORD`: 测试密码
- `TEST_EMAIL`: 测试邮箱
- `VIRTUAL_ENV`: 虚拟环境路径

### 版本号规范
- 主版本 (v1.0.0): 重大架构变更
- 次版本 (v1.1.0): 功能增加，向下兼容
- 修订版本 (v1.0.1): Bug修复，文档更新

## 🎓 最佳实践

### 开发实践
1. **尽早沟通**：不确定的地方尽早与用户确认
2. **小步快跑**：拆解为小功能，快速验证
3. **持续反馈**：每个阶段都获取用户反馈
4. **文档同步**：代码和文档同步更新
5. **测试驱动**：先写测试，再实现功能
6. **记忆完整**：记录所有关键信息

### 团队协作
1. **明确分工**：每个功能有明确的负责人
2. **定期同步**：每日站会，每周评审
3. **代码审查**：所有代码需要审查
4. **知识共享**：文档和记忆及时更新

## 📞 支持与贡献

### 问题反馈
如果遇到问题：
1. 检查环境配置是否正确
2. 查看示例代码和文档
3. 运行环境检查工具
4. 参考完整示例项目

### 贡献指南
欢迎贡献改进：
1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

### 联系方式
- **项目维护者**: [你的名称]
- **问题反馈**: [GitHub Issues]
- **文档更新**: 参考现有文档格式

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 🔄 更新记录

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 1.0.0 | 2026-02-24 | 初始版本发布 |
| 1.0.1 | 2026-02-24 | 添加完整示例和文档 |

---

## 🚀 开始使用

### 第一步：获取技能包
```bash
git clone https://github.com/yourusername/coding-skill.git
# 或直接复制文件
```

### 第二步：应用到你的项目
```bash
cd /path/to/your/project
cp /path/to/coding-skill/plan_template.md plan.md
# 编辑plan.md，开始你的项目
```

### 第三步：遵循流程开发
按照README中的流程，享受高质量的开发体验！

---

**记住：好的计划是成功的一半。花时间做好计划，可以节省大量的实施时间。**

**Happy Coding! 🎉**