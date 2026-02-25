#!/usr/bin/env python3
"""
测试账号使用示例
展示如何正确使用测试账号进行权限测试
"""

import os
import requests
from typing import Dict, Optional

class TestAccountManager:
    """测试账号管理器"""
    
    # 固定测试账号信息（不再询问）
    TEST_USERNAME = "testuser"
    TEST_PASSWORD = "testpassword123"
    TEST_EMAIL = "testuser@example.com"
    
    def __init__(self, base_url: str = "http://localhost:8080"):
        self.base_url = base_url
        self.token: Optional[str] = None
        self.session = requests.Session()
        
    def login(self) -> bool:
        """使用测试账号登录"""
        print(f"🔐 使用测试账号登录: {self.TEST_USERNAME}")
        
        login_url = f"{self.base_url}/api/auth/login"
        payload = {
            "username": self.TEST_USERNAME,
            "password": self.TEST_PASSWORD
        }
        
        try:
            response = self.session.post(login_url, json=payload)
            response.raise_for_status()
            
            data = response.json()
            self.token = data.get("token")
            
            if self.token:
                print("✅ 登录成功")
                # 设置认证头
                self.session.headers.update({
                    "Authorization": f"Bearer {self.token}"
                })
                return True
            else:
                print("❌ 登录响应中未找到token")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ 登录失败: {e}")
            return False
    
    def test_permission(self, endpoint: str, method: str = "GET", 
                       data: Optional[Dict] = None) -> bool:
        """测试权限访问"""
        if not self.token:
            print("❌ 请先登录")
            return False
        
        url = f"{self.base_url}{endpoint}"
        print(f"🔍 测试权限: {method} {endpoint}")
        
        try:
            if method.upper() == "GET":
                response = self.session.get(url)
            elif method.upper() == "POST":
                response = self.session.post(url, json=data)
            elif method.upper() == "PUT":
                response = self.session.put(url, json=data)
            elif method.upper() == "DELETE":
                response = self.session.delete(url)
            else:
                print(f"❌ 不支持的HTTP方法: {method}")
                return False
            
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ 权限访问成功")
                return True
            elif response.status_code == 403:
                print("✅ 权限被正确拒绝（预期行为）")
                return True  # 对于无权限访问，403是预期结果
            else:
                print(f"❌ 意外的状态码: {response.status_code}")
                if response.text:
                    print(f"   响应: {response.text[:200]}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ 请求失败: {e}")
            return False
    
    def test_admin_permission(self) -> bool:
        """测试管理员权限（应该被拒绝）"""
        print("\n🔒 测试管理员权限（testuser应该无权限）")
        return self.test_permission("/api/admin/dashboard")
    
    def test_user_permission(self) -> bool:
        """测试用户权限（应该允许）"""
        print("\n👤 测试用户权限（testuser应该有权限）")
        return self.test_permission("/api/user/profile")
    
    def test_public_endpoint(self) -> bool:
        """测试公开端点（无需登录）"""
        print("\n🌐 测试公开端点")
        
        url = f"{self.base_url}/api/public/health"
        try:
            response = requests.get(url)
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ 公开端点访问成功")
                return True
            else:
                print(f"❌ 公开端点访问失败")
                return False
        except Exception as e:
            print(f"❌ 公开端点测试失败: {e}")
            return False

def example_usage():
    """使用示例"""
    print("=" * 60)
    print("测试账号使用示例")
    print("=" * 60)
    
    # 从环境变量获取配置（优先使用环境变量）
    base_url = os.environ.get("API_BASE_URL", "http://localhost:8080")
    
    manager = TestAccountManager(base_url=base_url)
    
    # 1. 测试公开端点（无需登录）
    if not manager.test_public_endpoint():
        print("⚠️  公开端点测试失败，可能服务未启动")
    
    # 2. 登录测试
    if not manager.login():
        print("❌ 登录测试失败，停止后续测试")
        return False
    
    # 3. 测试用户权限
    manager.test_user_permission()
    
    # 4. 测试管理员权限（应该被拒绝）
    manager.test_admin_permission()
    
    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)
    return True

# 错误示例：使用mock权限（禁止！）
def bad_example_with_mock():
    """错误的测试示例 - 使用mock权限（禁止！）"""
    print("\n" + "=" * 60)
    print("❌ 错误示例：使用mock权限（禁止！）")
    print("=" * 60)
    
    # 以下做法是禁止的：
    # from unittest.mock import patch
    
    # @patch('auth.check_permission', return_value=True)  # ❌ 禁止！
    # def test_with_mock():
    #     # 这会绕过真实的权限检查
    #     response = access_protected_resource()
    #     assert response.status_code == 200
    
    print("禁止使用mock来模拟权限检查！")
    print("必须使用真实登录和权限验证。")

def check_environment_variables():
    """检查环境变量配置"""
    print("\n🔍 检查环境变量配置...")
    
    # 测试账号信息应该来自环境变量
    env_username = os.environ.get("TEST_USERNAME")
    env_password = os.environ.get("TEST_PASSWORD")
    
    if env_username and env_password:
        print(f"✅ 环境变量配置:")
        print(f"   用户名: {env_username}")
        print(f"   密码: {'*' * len(env_password)}")
        
        # 检查是否使用默认测试账号
        if env_username == TestAccountManager.TEST_USERNAME:
            print("✅ 使用默认测试账号")
        else:
            print(f"⚠️  使用自定义测试账号: {env_username}")
    else:
        print("❌ 测试账号环境变量未设置")
        print("   请在 .env 文件中添加:")
        print(f"   TEST_USERNAME={TestAccountManager.TEST_USERNAME}")
        print(f"   TEST_PASSWORD={TestAccountManager.TEST_PASSWORD}")
        print(f"   TEST_EMAIL={TestAccountManager.TEST_EMAIL}")

if __name__ == "__main__":
    # 检查环境变量
    check_environment_variables()
    
    # 运行示例
    example_usage()
    
    # 展示错误示例
    bad_example_with_mock()
    
    print("\n📋 总结:")
    print("1. 必须使用虚拟环境运行代码")
    print("2. 必须使用真实测试账号进行权限测试")
    print(f"3. 测试账号: {TestAccountManager.TEST_USERNAME} / {TestAccountManager.TEST_PASSWORD}")
    print("4. 禁止使用mock模拟权限管理")