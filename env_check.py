#!/usr/bin/env python3
"""
环境检查脚本
确保项目在正确的虚拟环境中运行，并配置了测试账号
"""

import sys
import os
import subprocess
from pathlib import Path

def check_virtual_environment():
    """检查是否在虚拟环境中运行"""
    print("🔍 检查虚拟环境...")

    # 如果在Claude Code环境中，跳过虚拟环境检查
    if os.environ.get('CLAUDE_CODE') or os.environ.get('CLAUDE_AGENT'):
        print("⚠️  Claude Code环境检测到，跳过虚拟环境检查")
        return True

    # 检查是否是conda环境
    if os.environ.get('CONDA_PREFIX') or os.environ.get('CONDA_DEFAULT_ENV'):
        print(f"✅ Conda环境: {os.environ.get('CONDA_DEFAULT_ENV', 'unknown')}")
        print(f"   Conda前缀: {os.environ.get('CONDA_PREFIX', 'unknown')}")
        return True

    # 检查Python是否在虚拟环境中
    if sys.prefix == sys.base_prefix:
        print("❌ 错误: 未在虚拟环境中运行！")
        print("   请先创建并激活虚拟环境:")
        print("   python -m venv venv")
        print("   source venv/bin/activate  # Linux/Mac")
        print("   venv\\Scripts\\activate   # Windows")
        return False

    # 检查VIRTUAL_ENV环境变量
    virtual_env = os.environ.get('VIRTUAL_ENV')
    if not virtual_env:
        print("❌ 错误: VIRTUAL_ENV环境变量未设置")
        return False

    print(f"✅ 虚拟环境: {virtual_env}")
    return True

def check_test_account_config():
    """检查测试账号配置"""
    print("\n🔍 检查测试账号配置...")
    
    required_vars = {
        'TEST_USERNAME': 'testuser',
        'TEST_PASSWORD': 'testpassword123',
        'TEST_EMAIL': 'testuser@example.com'
    }
    
    all_present = True
    for var_name, expected_value in required_vars.items():
        actual_value = os.environ.get(var_name)
        
        if not actual_value:
            print(f"❌ 缺失环境变量: {var_name}")
            all_present = False
        elif actual_value != expected_value:
            print(f"⚠️  环境变量 {var_name} 值不匹配:")
            print(f"   当前: {actual_value}")
            print(f"   期望: {expected_value}")
            # 不强制要求完全匹配，但给出警告
    
    if all_present:
        print("✅ 测试账号配置检查通过")
    else:
        print("📝 请在 .env 文件中添加:")
        for var_name, expected_value in required_vars.items():
            print(f"   {var_name}={expected_value}")
    
    return all_present

def check_dependencies():
    """检查项目依赖"""
    print("\n🔍 检查项目依赖...")
    
    # 检查requirements.txt是否存在
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("⚠️  未找到 requirements.txt 文件")
        return True  # 不是所有项目都有requirements.txt
    
    try:
        # 检查已安装的包
        result = subprocess.run(
            [sys.executable, "-m", "pip", "list", "--format=freeze"],
            capture_output=True,
            text=True,
            check=True
        )
        
        installed_packages = set(result.stdout.strip().split('\n'))
        
        # 读取requirements.txt
        with open(requirements_file, 'r') as f:
            required_packages = set(line.strip() for line in f if line.strip())
        
        # 检查缺失的包
        missing_packages = required_packages - installed_packages
        
        if missing_packages:
            print("❌ 缺失依赖包:")
            for package in missing_packages:
                print(f"   - {package}")
            print("\n   请运行: pip install -r requirements.txt")
            return False
        else:
            print("✅ 所有依赖包已安装")
            return True
            
    except subprocess.CalledProcessError as e:
        print(f"❌ 检查依赖时出错: {e}")
        return False

def check_project_structure():
    """检查项目结构"""
    print("\n🔍 检查项目结构...")
    
    required_dirs = ['src', 'tests', 'config']
    required_files = ['.env.example', 'README.md']
    
    all_good = True
    
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"✅ 目录存在: {dir_name}/")
        else:
            print(f"⚠️  目录缺失: {dir_name}/")
            all_good = False
    
    for file_name in required_files:
        if Path(file_name).exists():
            print(f"✅ 文件存在: {file_name}")
        else:
            print(f"⚠️  文件缺失: {file_name}")
            all_good = False
    
    return all_good

def setup_test_account():
    """设置测试账号环境变量"""
    print("\n🔧 设置测试账号环境变量...")
    
    env_vars = {
        'TEST_USERNAME': 'testuser',
        'TEST_PASSWORD': 'testpassword123', 
        'TEST_EMAIL': 'testuser@example.com'
    }
    
    # 检查.env文件
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ 未找到 .env 文件")
        print("   请从 .env.example 复制创建:")
        print("   cp .env.example .env")
        return False
    
    # 读取现有.env文件
    with open(env_file, 'r') as f:
        content = f.read()
    
    # 添加缺失的环境变量
    updated = False
    for var_name, value in env_vars.items():
        if f"{var_name}=" not in content:
            content += f"\n{var_name}={value}"
            updated = True
            print(f"✅ 添加: {var_name}={value}")
    
    if updated:
        # 写回文件
        with open(env_file, 'w') as f:
            f.write(content)
        print("✅ .env 文件已更新")
    else:
        print("✅ 所有测试账号变量已存在")
    
    # 设置环境变量
    for var_name, value in env_vars.items():
        os.environ[var_name] = value
    
    return True

def main():
    """主函数"""
    print("=" * 60)
    print("Coding Skill - 环境检查工具")
    print("=" * 60)
    
    checks = [
        ("虚拟环境", check_virtual_environment),
        ("项目结构", check_project_structure),
        ("依赖检查", check_dependencies),
        ("测试账号", check_test_account_config),
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        try:
            if not check_func():
                all_passed = False
        except Exception as e:
            print(f"❌ {check_name} 检查失败: {e}")
            all_passed = False
    
    if not all_passed:
        print("\n" + "=" * 60)
        print("❌ 环境检查未通过")
        print("=" * 60)

        # 在Claude Code环境中，自动尝试设置而不询问
        # 检查是否在非交互式环境（如Claude Code）
        if os.environ.get('CLAUDE_CODE') or not sys.stdin.isatty():
            print("\n自动设置测试账号环境变量...")
            setup_test_account()
        else:
            # 只有在交互式终端中才询问
            try:
                response = input("\n是否自动设置测试账号环境变量？(y/n): ")
                if response.lower() == 'y':
                    setup_test_account()
            except EOFError:
                print("\n自动设置测试账号环境变量...")
                setup_test_account()

        print("\n请修复上述问题后重新运行检查。")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ 所有环境检查通过！可以开始开发。")
    print("=" * 60)
    
    # 显示当前配置
    print("\n📋 当前配置:")
    print(f"   虚拟环境: {os.environ.get('VIRTUAL_ENV', '未设置')}")
    print(f"   Python路径: {sys.executable}")
    print(f"   测试用户: {os.environ.get('TEST_USERNAME', '未设置')}")
    print(f"   测试邮箱: {os.environ.get('TEST_EMAIL', '未设置')}")

if __name__ == "__main__":
    main()