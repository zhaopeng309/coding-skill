# Coding Skill 使用示例

## 🎯 快速开始示例

### 示例1: 创建新项目
```bash
# 1. 创建项目目录
mkdir my-awesome-project
cd my-awesome-project

# 2. 使用Coding Skill模板创建Plan
cp /path/to/coding-skill/plan_template.md plan.md

# 3. 编辑Plan，与用户沟通
# 编辑plan.md，填充项目信息

# 4. 用户批准后，初始化项目
python /path/to/coding-skill/env_check.py
python /path/to/coding-skill/plan_manager.py --init
git init

# 5. 开始开发第一个功能
git checkout -b feature/F-1.1
# 实现功能...
```

### 示例2: 环境检查
```bash
# 在项目根目录运行
python /path/to/coding-skill/env_check.py

# 输出示例:
# ========================================================
# Coding Skill - 环境检查工具
# ========================================================
# 🔍 检查虚拟环境...
# ✅ 虚拟环境: /path/to/project/venv
# 
# 🔍 检查测试账号配置...
# ✅ 测试账号配置检查通过
# 
# 🔍 检查项目依赖...
# ✅ 所有依赖包已安装
# 
# ========================================================
# ✅ 所有环境检查通过！可以开始开发。
# ========================================================
```

### 示例3: Git提交功能
```python
# 在Python脚本中使用
from git_tools import GitCommitManager

manager = GitCommitManager(".")

# 提交功能F-1.1
manager.commit_feature(
    feature_id="F-1.1",
    feature_name="实现用户登录功能",
    changes=[
        "添加登录API端点 /api/auth/login",
        "实现JWT token生成和验证", 
        "添加登录表单验证",
        "使用测试账号: testuser/testpassword123"
    ],
    test_result="✅ 通过所有测试用例",
    version="v0.1.0"
)

# 输出:
# ✅ 功能提交成功: F-1.1
#    提交信息: feat(F-1.1): 实现用户登录功能
```

### 示例4: Plan版本管理
```python
from plan_manager import PlanManager

manager = PlanManager(".")

# 创建新版本
manager.create_new_version(
    new_content="# 新版Plan内容...",
    new_version="1.1.0",
    change_reason="新增文件上传功能",
    changes=["添加F-2.1文件上传功能", "更新功能优先级"],
    affected_features=["F-2.1"]
)

# 回退到之前版本
manager.revert_to_version(
    target_version="1.0.0",
    reason="文件上传功能需要重新设计"
)

# 列出所有版本
versions = manager.list_versions()
print(f"可用版本: {', '.join(versions)}")
```

## 📋 实际项目示例

### 项目: 用户管理系统

#### 步骤1: 创建Plan
```markdown
# 用户管理系统开发计划 v1.0.0

## 项目概述
开发一个完整的用户管理系统，支持用户注册、登录、权限管理。

## 功能拆解
### 层级1: 用户认证
#### F-1.1: 用户登录
- **ID**: F-1.1
- **描述**: 用户通过邮箱和密码登录
- **输入**: email, password
- **输出**: JWT token, 用户信息
- **测试用例**: 正确/错误密码测试
- **预估工时**: 4小时
- **优先级**: P0

#### F-1.2: 用户注册
- **ID**: F-1.2  
- **描述**: 新用户注册账号
- **输入**: email, password, username
- **输出**: 用户ID
- **测试用例**: 重复邮箱测试
- **预估工时**: 6小时
- **优先级**: P0
```

#### 步骤2: 环境设置
```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 安装依赖
pip install fastapi uvicorn pydantic pytest

# 配置测试账号
echo "TEST_USERNAME=testuser" >> .env
echo "TEST_PASSWORD=testpassword123" >> .env

# 初始化Git
git init
echo "venv/" >> .gitignore
echo ".env" >> .gitignore

# 设置Plan目录
python /path/to/coding-skill/plan_manager.py --init
```

#### 步骤3: 实现功能F-1.1
```python
# src/auth.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI()

class LoginRequest(BaseModel):
    email: str
    password: str

@app.post("/api/auth/login")
async def login(request: LoginRequest):
    """用户登录 - 功能F-1.1"""
    
    # 使用真实测试账号验证（禁止mock！）
    if (request.email == os.getenv("TEST_EMAIL", "testuser@example.com") and
        request.password == os.getenv("TEST_PASSWORD", "testpassword123")):
        
        return {
            "token": "jwt_token_here",
            "user": {
                "id": "user_001",
                "email": request.email,
                "username": "testuser"
            }
        }
    
    raise HTTPException(status_code=401, detail="登录失败")
```

#### 步骤4: 编写测试
```python
# tests/test_auth.py
import pytest
from fastapi.testclient import TestClient
from src.auth import app
import os

client = TestClient(app)

def test_login_success():
    """测试登录成功 - 使用真实测试账号"""
    response = client.post("/api/auth/login", json={
        "email": os.getenv("TEST_EMAIL", "testuser@example.com"),
        "password": os.getenv("TEST_PASSWORD", "testpassword123")
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert data["user"]["email"] == "testuser@example.com"

def test_login_failure():
    """测试登录失败"""
    response = client.post("/api/auth/login", json={
        "email": "wrong@example.com",
        "password": "wrongpassword"
    })
    
    assert response.status_code == 401
```

#### 步骤5: 提交功能
```bash
# 创建功能分支
git checkout -b feature/F-1.1

# 添加文件
git add src/auth.py tests/test_auth.py

# 使用工具提交
python /path/to/coding-skill/git_tools.py \
  --feature F-1.1 \
  --name "实现用户登录功能" \
  --changes "添加登录API端点,实现JWT验证,编写测试用例" \
  --test-result "✅ 通过" \
  --version "v0.1.0"

# 输出提交信息:
# feat(F-1.1): 实现用户登录功能
# 
# - 添加登录API端点
# - 实现JWT验证
# - 编写测试用例
# 
# 版本: v0.1.0
# 功能ID: F-1.1
# 测试结果: ✅ 通过
# 提交时间: 2026-02-24 17:30:00
```

#### 步骤6: 更新Plan版本
```python
# 标记F-1.1为已完成
from plan_manager import PlanManager

manager = PlanManager(".")

# 读取当前Plan
current_content = manager.get_current_content()

# 更新内容，标记F-1.1为已完成
updated_content = current_content.replace(
    "#### F-1.1: 用户登录",
    "#### F-1.1: 用户登录 ✅ 已完成"
)

# 创建新版本
manager.create_new_version(
    new_content=updated_content,
    new_version="1.0.1",
    change_reason="完成功能F-1.1用户登录",
    changes=["标记F-1.1为已完成", "更新项目进度"],
    affected_features=["F-1.1"]
)
```

## 🔧 命令行工具示例

### env_check.py
```bash
# 基本检查
python env_check.py

# 严格模式（所有检查必须通过）
python env_check.py --strict

# 自动修复问题
python env_check.py --fix

# 只检查特定项目
python env_check.py --project /path/to/project

# 输出JSON格式
python env_check.py --json
```

### git_tools.py
```bash
# 提交功能
python git_tools.py --feature F-1.1 --name "功能名称"

# 带详细变更描述
python git_tools.py \
  --feature F-1.1 \
  --name "用户登录" \
  --changes "添加API端点,实现验证,编写测试" \
  --test-result "✅ 通过" \
  --version "v0.1.0"

# 合并到main分支
python git_tools.py --merge --feature F-1.1

# 查看提交历史
python git_tools.py --history --limit 10
```

### plan_manager.py
```bash
# 初始化Plan目录
python plan_manager.py --init

# 创建新版本
python plan_manager.py \
  --version 1.1.0 \
  --reason "新增功能" \
  --changes "添加F-2.1" \
  --affected F-2.1

# 回退版本
python plan_manager.py --revert 1.0.0 --reason "需要重新设计"

# 列出所有版本
python plan_manager.py --list

# 比较版本
python plan_manager.py --compare 1.0.0 1.1.0
```

## 🧪 测试场景示例

### 场景1: 新团队成员加入
```bash
# 新成员克隆项目后
git clone project-url
cd project

# 运行环境检查
python /path/to/coding-skill/env_check.py
# 自动检查环境，提示缺失配置

# 查看当前Plan
cat plan/current

# 查看功能状态
ls plan/features/

# 开始开发新功能
git checkout -b feature/F-2.1
```

### 场景2: 功能需要重新设计
```bash
# 发现F-2.1设计有问题
# 回退到之前的Plan版本
python /path/to/coding-skill/plan_manager.py --revert 1.0.0

# 重新设计功能
# 编辑plan/features/F-2.1_文件上传.md

# 创建新Plan版本
python /path/to/coding-skill/plan_manager.py \
  --version 1.2.0 \
  --reason "重新设计文件上传功能" \
  --changes "更新F-2.1设计文档" \
  --affected F-2.1
```

### 场景3: 项目评审
```bash
# 准备评审材料
# 1. 当前Plan版本
cat plan/current

# 2. 变更记录
ls plan/changes/

# 3. 提交历史
git log --oneline -10

# 4. 测试结果
pytest tests/ --cov=src

# 5. 环境状态
python /path/to/coding-skill/env_check.py
```

## 📊 集成到CI/CD流程

### GitHub Actions示例
```yaml
name: Coding Skill CI

on: [push, pull_request]

jobs:
  coding-skill-check:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install pytest fastapi
        
    - name: Run Coding Skill checks
      run: |
        # 环境检查
        python tools/coding-skill/env_check.py --strict
        
        # 运行测试
        pytest tests/ --cov=src
        
        # 检查Plan版本
        python tools/coding-skill/plan_manager.py --validate
        
    - name: Check commit messages
      run: |
        # 验证提交信息规范
        python tools/coding-skill/git_tools.py --validate-commits
```

## 🔗 与其他工具集成

### 与VS Code集成
```json
// .vscode/settings.json
{
  "python.pythonPath": "venv/bin/python",
  "python.testing.pytestEnabled": true,
  "python.testing.unittestEnabled": false,
  "editor.formatOnSave": true,
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true,
    "venv": true
  }
}

// .vscode/tasks.json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Coding Skill Check",
      "type": "shell",
      "command": "python tools/coding-skill/env_check.py",
      "group": "test"
    },
    {
      "label": "Run Tests",
      "type": "shell", 
      "command": "pytest tests/",
      "group": "test"
    }
  ]
}
```

### 与Docker集成
```dockerfile
FROM python:3.10-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y git

# 复制Coding Skill工具
COPY tools/coding-skill /opt/coding-skill

# 设置工作目录
WORKDIR /app

# 复制项目文件
COPY . .

# 运行环境检查
RUN python /opt/coding-skill/env_check.py --check-only

# 安装Python依赖
RUN pip install -r requirements.txt

# 运行测试
RUN pytest tests/ --cov=src

CMD ["python", "src/main.py"]
```

## 🎓 学习路径

### 初学者
1. 阅读 `README.md` 了解功能
2. 运行 `full_example.py` 查看完整流程
3. 尝试 `env_check.py` 工具
4. 创建简单的测试项目

### 中级用户
1. 学习 `git_tools.py` 的高级功能
2. 掌握 `plan_manager.py` 的版本管理
3. 集成到现有项目
4. 自定义配置和模板

### 高级用户
1. 扩展工具功能
2. 集成到CI/CD流程
3. 创建自定义检查规则
4. 贡献代码和改进

## 📞 获取帮助

### 查看文档
```bash
# 查看完整文档
cat README.md

# 查看快速指南
cat QUICK_GUIDE.md

# 查看使用示例
cat USAGE_EXAMPLES.md
```

### 运行示例
```bash
# 运行完整示例
python full_example.py

# 查看示例项目
cd example_project/
ls -la
```

### 获取工具帮助
```bash
# 查看工具帮助
python env_check.py --help
python git_tools.py --help  
python plan_manager.py --help
```

---

**记住：实践是最好的学习方式。从一个小项目开始，逐步应用Coding Skill的所有功能。**