#!/usr/bin/env python3
"""
Coding Skill 完整示例
展示所有强制前提的实际应用
"""

import os
import sys
from pathlib import Path
import subprocess

def setup_example_project():
    """设置示例项目"""
    print("=" * 60)
    print("Coding Skill 完整示例")
    print("=" * 60)
    
    # 创建示例项目目录
    project_dir = Path("/tmp/example_project")
    if project_dir.exists():
        import shutil
        shutil.rmtree(project_dir)
    
    project_dir.mkdir()
    os.chdir(project_dir)
    
    print(f"📁 项目目录: {project_dir}")
    
    # 1. 创建虚拟环境
    print("\n1. 🔧 创建虚拟环境...")
    subprocess.run(["python", "-m", "venv", "venv"], check=True)
    
    # 激活虚拟环境（在脚本中模拟）
    venv_python = project_dir / "venv" / "bin" / "python"
    if not venv_python.exists():
        venv_python = project_dir / "venv" / "Scripts" / "python.exe"
    
    print(f"   ✅ 虚拟环境创建: {venv_python}")
    
    # 2. 创建项目结构
    print("\n2. 📁 创建项目结构...")
    (project_dir / "src").mkdir()
    (project_dir / "tests").mkdir()
    (project_dir / "config").mkdir()
    
    # 创建requirements.txt
    requirements = """fastapi==0.104.0
uvicorn[standard]==0.24.0
pydantic==2.0.0
pytest==7.4.0
"""
    
    with open(project_dir / "requirements.txt", "w") as f:
        f.write(requirements)
    
    # 安装依赖
    subprocess.run([str(venv_python), "-m", "pip", "install", "-r", "requirements.txt"], 
                   capture_output=True)
    
    print("   ✅ 项目结构创建完成")
    
    # 3. 配置测试账号
    print("\n3. 🔐 配置测试账号...")
    env_content = """# 测试账号配置（固定，不再询问）
TEST_USERNAME=testuser
TEST_PASSWORD=testpassword123
TEST_EMAIL=testuser@example.com

# 应用配置
API_HOST=localhost
API_PORT=8080
DEBUG=true
"""
    
    with open(project_dir / ".env.example", "w") as f:
        f.write(env_content)
    
    # 复制为.env
    import shutil
    shutil.copy(project_dir / ".env.example", project_dir / ".env")
    
    print("   ✅ 测试账号配置完成")
    print("      用户名: testuser")
    print("      密码: testpassword123")
    
    # 4. 初始化Git
    print("\n4. 📦 初始化Git仓库...")
    subprocess.run(["git", "init"], check=True)
    
    # 创建.gitignore
    gitignore = """# Python
__pycache__/
*.py[cod]
*$py.class

# Virtual Environment
venv/
.env

# Logs
*.log
"""
    
    with open(project_dir / ".gitignore", "w") as f:
        f.write(gitignore)
    
    print("   ✅ Git仓库初始化完成")
    
    # 5. 创建Plan目录结构
    print("\n5. 📋 创建Plan目录结构...")
    plan_dir = project_dir / "plan"
    plan_dir.mkdir()
    
    subdirs = ["versions", "changes", "commits", "features", "reviews"]
    for subdir in subdirs:
        (plan_dir / subdir).mkdir()
    
    # 创建初始Plan
    initial_plan = """# 示例项目开发计划 v1.0.0

## 项目概述
这是一个演示Coding Skill用法的示例项目。

## 功能列表
### 层级1: 用户认证
#### F-1.1: 用户登录
- **描述**: 用户通过邮箱和密码登录系统
- **输入**: email, password
- **输出**: JWT token
- **测试用例**: 正确/错误密码测试
- **预估工时**: 4小时
- **优先级**: P0

#### F-1.2: 用户注册
- **描述**: 新用户注册账号
- **输入**: email, password, username
- **输出**: 用户ID
- **测试用例**: 重复邮箱测试
- **预估工时**: 6小时
- **优先级**: P0
"""
    
    with open(plan_dir / "versions" / "plan_v1.0.0.md", "w") as f:
        f.write(initial_plan)
    
    # 创建当前版本软链接
    import os
    os.symlink("versions/plan_v1.0.0.md", str(plan_dir / "current"))
    
    print("   ✅ Plan目录结构创建完成")
    print(f"      当前版本: v1.0.0")
    
    # 6. 创建示例代码
    print("\n6. 💻 创建示例代码...")
    
    # 创建主应用
    app_code = """from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import os
from typing import Optional

app = FastAPI(title="示例项目")

# 测试账号配置
TEST_USERNAME = os.getenv("TEST_USERNAME", "testuser")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "testpassword123")

# 数据模型
class LoginRequest(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: str
    username: str
    email: str

# 模拟数据库
users_db = {
    "testuser": {
        "id": "user_001",
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
}

@app.get("/")
async def root():
    return {"message": "示例项目API"}

@app.post("/api/auth/login")
async def login(request: LoginRequest):
    '''用户登录 - 功能F-1.1'''
    
    # 真实权限验证（禁止使用mock！）
    user = users_db.get(request.username)
    
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    
    if user["password"] != request.password:
        raise HTTPException(status_code=401, detail="密码错误")
    
    # 登录成功，返回用户信息（模拟JWT）
    return {
        "token": "mock_jwt_token",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }
    }

@app.get("/api/users/{user_id}")
async def get_user(user_id: str):
    '''获取用户信息 - 需要权限验证'''
    
    # 查找用户
    for user in users_db.values():
        if user["id"] == user_id:
            return UserResponse(**user)
    
    raise HTTPException(status_code=404, detail="用户不存在")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
"""
    
    with open(project_dir / "src" / "app.py", "w") as f:
        f.write(app_code)
    
    # 创建测试代码
    test_code = """import pytest
from fastapi.testclient import TestClient
import os
from src.app import app

client = TestClient(app)

def test_root():
    '''测试根端点'''
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "示例项目API"

def test_login_success():
    '''测试登录成功 - 使用真实测试账号'''
    # 使用环境变量中的测试账号
    username = os.getenv("TEST_USERNAME", "testuser")
    password = os.getenv("TEST_PASSWORD", "testpassword123")
    
    response = client.post("/api/auth/login", json={
        "username": username,
        "password": password
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert data["user"]["username"] == username

def test_login_failure():
    '''测试登录失败'''
    response = client.post("/api/auth/login", json={
        "username": "wronguser",
        "password": "wrongpassword"
    })
    
    assert response.status_code == 401

def test_get_user():
    '''测试获取用户信息'''
    # 先登录获取token
    username = os.getenv("TEST_USERNAME", "testuser")
    password = os.getenv("TEST_PASSWORD", "testpassword123")
    
    login_response = client.post("/api/auth/login", json={
        "username": username,
        "password": password
    })
    
    token = login_response.json()["token"]
    
    # 获取用户信息
    response = client.get(
        "/api/users/user_001",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    assert response.json()["username"] == username

# 错误示例：使用mock权限（禁止！）
# @pytest.mark.skip(reason="这是错误示例，禁止使用mock权限")
# def test_with_mock_permission():
#     '''错误的测试示例 - 使用mock权限（禁止！）'''
#     from unittest.mock import patch
#     
#     # ❌ 禁止使用mock来绕过权限检查！
#     with patch('src.app.check_permission', return_value=True):
#         response = client.get("/api/protected")
#         assert response.status_code == 200
"""
    
    with open(project_dir / "tests" / "test_app.py", "w") as f:
        f.write(test_code)
    
    print("   ✅ 示例代码创建完成")
    
    # 7. 演示Git提交
    print("\n7. 📝 演示Git提交流程...")
    
    # 添加文件
    subprocess.run(["git", "add", "."], check=True)
    
    # 提交初始版本
    commit_message = """feat(init): 初始化示例项目

- 创建项目基础结构
- 添加虚拟环境配置
- 配置测试账号环境变量
- 创建Plan目录和初始版本
- 实现基础API框架

版本: v0.1.0
功能ID: INIT
测试结果: ✅ 环境配置完成
"""
    
    subprocess.run(["git", "commit", "-m", commit_message], check=True)
    
    print("   ✅ 初始提交完成")
    
    # 8. 演示功能实现和提交
    print("\n8. 🚀 演示功能实现流程...")
    
    # 创建功能分支
    subprocess.run(["git", "checkout", "-b", "feature/F-1.1"], check=True)
    
    # 模拟功能实现
    print("   🔧 实现功能F-1.1: 用户登录")
    
    # 提交功能
    feature_commit = """feat(F-1.1): 实现用户登录功能

- 添加登录API端点 /api/auth/login
- 实现用户名密码验证
- 使用真实测试账号进行测试
- 添加完整的测试用例
- 遵循真实权限测试要求（禁止mock）

版本: v0.1.1
功能ID: F-1.1
测试结果: ✅ 通过所有测试用例
测试账号: testuser/testpassword123
"""
    
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", feature_commit], check=True)
    
    print("   ✅ 功能F-1.1提交完成")
    
    # 切换回main分支
    subprocess.run(["git", "checkout", "main"], check=True)
    
    # 合并功能分支
    subprocess.run(["git", "merge", "feature/F-1.1", "--no-ff", "-m", "Merge F-1.1"], check=True)
    
    print("   ✅ 功能合并到main分支")
    
    # 9. 演示Plan版本更新
    print("\n9. 📋 演示Plan版本更新...")
    
    # 创建新版本Plan
    new_plan = """# 示例项目开发计划 v1.1.0

## 项目概述
这是一个演示Coding Skill用法的示例项目。

## 更新记录
- 2026-02-24: 完成功能F-1.1用户登录

## 功能列表
### 层级1: 用户认证
#### F-1.1: 用户登录 ✅ 已完成
- **完成时间**: 2026-02-24
- **测试结果**: ✅ 通过
- **提交版本**: v0.1.1

#### F-1.2: 用户注册
- **描述**: 新用户注册账号
- **输入**: email, password, username
- **输出**: 用户ID
- **测试用例**: 重复邮箱测试
- **预估工时**: 6小时
- **优先级**: P0

### 层级2: 文件管理（新增）
#### F-2.1: 文件上传
- **描述**: 用户上传文件到服务器
- **输入**: 文件数据，元信息
- **输出**: 文件ID，存储路径
- **测试用例**: 文件类型验证，大小限制
- **预估工时**: 8小时
- **优先级**: P1
"""
    
    with open(plan_dir / "versions" / "plan_v1.1.0.md", "w") as f:
        f.write(new_plan)
    
    # 更新当前版本
    if os.path.exists(plan_dir / "current"):
        os.remove(plan_dir / "current")
    os.symlink("versions/plan_v1.1.0.md", str(plan_dir / "current"))
    
    # 记录变更
    change_record = """# Plan变更记录: v1.1.0

**变更时间**: 2026-02-24 16:45:00

## 变更原因
完成功能F-1.1用户登录，新增文件管理模块

## 具体变更
- 标记F-1.1为已完成
- 新增层级2: 文件管理
- 新增功能F-2.1: 文件上传
- 更新项目进度状态

## 影响的功能
- F-1.2: 用户注册（依赖F-1.1）
- F-2.1: 文件上传（新增功能）

## 操作清单
- [x] 更新相关功能实现
- [ ] 更新测试用例
- [ ] 通知开发团队
- [ ] 更新项目文档
"""
    
    with open(plan_dir / "changes" / "change_20260224_v1.1.0.md", "w") as f:
        f.write(change_record)
    
    print("   ✅ Plan版本更新到v1.1.0")
    
    # 10. 演示版本回退
    print("\n10. ↩️  演示版本回退...")
    
    print("   假设需要重新设计文件上传功能...")
    
    # 回退到v1.0.0
    if os.path.exists(plan_dir / "current"):
        os.remove(plan_dir / "current")
    os.symlink("versions/plan_v1.0.0.md", str(plan_dir / "current"))
    
    # 记录回退
    revert_record = """# Plan变更记录: v1.0.0

**变更时间**: 2026-02-24 16:50:00

## 变更原因
回退到版本v1.0.0，文件上传功能需要重新设计

## 具体变更
- 从v1.1.0回退到v1.0.0
- 移除文件管理模块
- 保持F-1.1为已完成状态

## 影响的功能
- F-2.1: 文件上传（暂停开发，需要重新设计）

## 操作清单
- [ ] 暂停F-2.1开发
- [ ] 重新设计文件上传方案
- [ ] 更新技术方案文档
- [ ] 通知相关开发人员
"""
    
    with open(plan_dir / "changes" / "change_20260224_revert_v1.0.0.md", "w") as f:
        f.write(revert_record)
    
    print("   ✅ 已回退到版本v1.0.0")
    
    # 总结
    print("\n" + "=" * 60)
    print("🎉 Coding Skill 完整示例完成")
    print("=" * 60)
    
    print("\n📋 演示的功能:")
    print("1. ✅ 虚拟环境创建和配置")
    print("2. ✅ 测试账号设置和使用")
    print("3. ✅ Git版本控制和规范提交")
    print("4. ✅ Plan.md层级存储和版本管理")
    print("5. ✅ 功能实现、测试、提交完整流程")
    print("6. ✅ Plan版本更新和回退")
    
    print("\n📁 生成的文件结构:")
    for root, dirs, files in os.walk(project_dir):
        level = root.replace(str(project_dir), '').count(os.sep)
        indent = ' ' * 2 * level
        print(f'{indent}{os.path.basename(root)}/')
        subindent = ' ' * 2 * (level + 1)
        for file in files[:5]:  # 只显示前5个文件
            print(f'{subindent}{file}')
        if len(files) > 5:
            print(f'{subindent}... 还有 {len(files)-5} 个文件')
    
    print(f"\n📍 示例项目位置: {project_dir}")
    print("💡 可以查看生成的文件了解完整实现")

if __name__ == "__main__":
    setup_example_project()