#!/usr/bin/env python3
"""
Git版本控制工具
用于规范化的Git提交和版本管理
"""

import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import re

class GitCommitManager:
    """Git提交管理器"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).absolute()
        self.git_dir = self.project_path / ".git"
        
    def check_git_initialized(self) -> bool:
        """检查Git是否已初始化"""
        return self.git_dir.exists()
    
    def initialize_git(self) -> bool:
        """初始化Git仓库"""
        if self.check_git_initialized():
            print("✅ Git仓库已初始化")
            return True
        
        try:
            result = subprocess.run(
                ["git", "init"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            print("✅ Git仓库初始化成功")
            
            # 创建.gitignore文件
            self.create_gitignore()
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Git初始化失败: {e}")
            return False
    
    def create_gitignore(self):
        """创建.gitignore文件"""
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
.virtualenv/
.venv/

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Environment variables
.env
.env.local

# Test coverage
.coverage
htmlcov/

# PyCharm
.idea/

# Project specific
plan/current
"""
        
        gitignore_path = self.project_path / ".gitignore"
        if not gitignore_path.exists():
            with open(gitignore_path, 'w') as f:
                f.write(gitignore_content)
            print("✅ .gitignore文件创建成功")
    
    def get_current_branch(self) -> str:
        """获取当前分支"""
        try:
            result = subprocess.run(
                ["git", "branch", "--show-current"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return "main"
    
    def create_feature_branch(self, feature_id: str) -> bool:
        """创建功能分支"""
        branch_name = f"feature/{feature_id}"
        
        try:
            # 切换到main分支
            subprocess.run(
                ["git", "checkout", "main"],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            # 创建并切换到功能分支
            subprocess.run(
                ["git", "checkout", "-b", branch_name],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            print(f"✅ 创建并切换到功能分支: {branch_name}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 创建功能分支失败: {e}")
            return False
    
    def commit_feature(self, feature_id: str, feature_name: str, 
                      changes: List[str], test_result: str = "✅ 通过",
                      version: str = None) -> bool:
        """提交功能实现"""
        
        # 生成提交信息
        commit_message = self.generate_commit_message(
            feature_id, feature_name, changes, test_result, version
        )
        
        try:
            # 添加所有文件
            subprocess.run(
                ["git", "add", "."],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            # 提交
            result = subprocess.run(
                ["git", "commit", "-m", commit_message],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            print(f"✅ 功能提交成功: {feature_id}")
            print(f"   提交信息: {commit_message.split('\\n')[0]}")
            
            # 记录提交信息到文件
            self.record_commit(feature_id, commit_message)
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 提交失败: {e}")
            if e.stderr:
                print(f"   错误: {e.stderr}")
            return False
    
    def generate_commit_message(self, feature_id: str, feature_name: str,
                               changes: List[str], test_result: str,
                               version: str = None) -> str:
        """生成规范的提交信息"""
        
        # 如果没有提供版本号，自动生成
        if not version:
            version = self.get_next_version(feature_id)
        
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 构建提交信息
        lines = [
            f"feat({feature_id}): {feature_name}",
            "",
            *[f"- {change}" for change in changes],
            "",
            f"版本: {version}",
            f"功能ID: {feature_id}",
            f"测试结果: {test_result}",
            f"提交时间: {current_date}",
            "",
            "遵循Coding Skill规范提交"
        ]
        
        return "\n".join(lines)
    
    def get_next_version(self, feature_id: str) -> str:
        """获取下一个版本号"""
        # 从功能ID中提取主版本号
        # F-1.1 → v0.1.0, F-2.3 → v0.2.0
        match = re.match(r'F-(\d+)\.\d+', feature_id)
        if match:
            major = int(match.group(1))
            return f"v0.{major}.0"
        
        # 默认版本
        return "v0.1.0"
    
    def record_commit(self, feature_id: str, commit_message: str):
        """记录提交信息到文件"""
        commit_dir = self.project_path / "plan" / "commits"
        commit_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        commit_file = commit_dir / f"commit_{timestamp}_{feature_id}.md"
        
        with open(commit_file, 'w', encoding='utf-8') as f:
            f.write(f"# 提交记录: {feature_id}\n\n")
            f.write(f"**时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("## 提交信息\n```\n")
            f.write(commit_message)
            f.write("\n```\n\n")
            
            # 添加Git状态信息
            try:
                status_result = subprocess.run(
                    ["git", "status", "--short"],
                    cwd=self.project_path,
                    capture_output=True,
                    text=True,
                    check=True
                )
                if status_result.stdout.strip():
                    f.write("## 文件变更\n```\n")
                    f.write(status_result.stdout)
                    f.write("\n```\n")
            except:
                pass
    
    def merge_to_main(self, feature_id: str) -> bool:
        """合并到main分支"""
        try:
            # 切换到main分支
            subprocess.run(
                ["git", "checkout", "main"],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            # 合并功能分支
            branch_name = f"feature/{feature_id}"
            result = subprocess.run(
                ["git", "merge", branch_name, "--no-ff", "-m", f"Merge {feature_id}"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            print(f"✅ 功能合并到main分支: {feature_id}")
            
            # 删除功能分支
            subprocess.run(
                ["git", "branch", "-d", branch_name],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 合并失败: {e}")
            return False
    
    def get_commit_history(self, limit: int = 10) -> List[Dict]:
        """获取提交历史"""
        try:
            result = subprocess.run(
                ["git", "log", f"--oneline", f"-n{limit}"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            commits = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    parts = line.split(' ', 1)
                    if len(parts) == 2:
                        commits.append({
                            "hash": parts[0],
                            "message": parts[1]
                        })
            
            return commits
        except subprocess.CalledProcessError:
            return []
    
    def tag_version(self, version: str, message: str = "") -> bool:
        """创建版本标签"""
        try:
            if not message:
                message = f"Release {version}"
            
            subprocess.run(
                ["git", "tag", "-a", version, "-m", message],
                cwd=self.project_path,
                capture_output=True,
                check=True
            )
            
            print(f"✅ 创建版本标签: {version}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 创建标签失败: {e}")
            return False

class PlanVersionManager:
    """Plan.md版本管理器"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).absolute()
        self.plan_dir = self.project_path / "plan"
        
    def setup_plan_structure(self):
        """设置Plan目录结构"""
        self.plan_dir.mkdir(exist_ok=True)
        
        # 创建子目录
        (self.plan_dir / "changes").mkdir(exist_ok=True)
        (self.plan_dir / "commits").mkdir(exist_ok=True)
        (self.plan_dir / "versions").mkdir(exist_ok=True)
        
        print(f"✅ Plan目录结构创建: {self.plan_dir}")
    
    def save_plan_version(self, plan_content: str, version: str, 
                         change_reason: str = "") -> bool:
        """保存Plan版本"""
        try:
            # 保存版本文件
            version_file = self.plan_dir / f"plan_v{version}.md"
            with open(version_file, 'w', encoding='utf-8') as f:
                f.write(plan_content)
            
            # 更新当前版本软链接
            current_link = self.plan_dir / "current"
            if current_link.exists():
                current_link.unlink()
            
            # 创建软链接（或复制文件）
            import os
            os.symlink(f"plan_v{version}.md", str(current_link))
            
            # 记录变更
            if change_reason:
                self.record_change(version, change_reason)
            
            print(f"✅ Plan版本保存: v{version}")
            return True
            
        except Exception as e:
            print(f"❌ 保存Plan版本失败: {e}")
            return False
    
    def record_change(self, version: str, reason: str):
        """记录变更原因"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        change_file = self.plan_dir / "changes" / f"change_{timestamp}_v{version}.md"
        
        with open(change_file, 'w', encoding='utf-8') as f:
            f.write(f"# Plan变更记录: v{version}\n\n")
            f.write(f"**变更时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("## 变更原因\n\n")
            f.write(f"{reason}\n\n")
            f.write("## 影响的功能\n\n")
            f.write("- [ ] 需要更新相关功能实现\n")
            f.write("- [ ] 需要更新测试用例\n")
            f.write("- [ ] 需要通知相关开发人员\n")
    
    def list_versions(self) -> List[str]:
        """列出所有Plan版本"""
        versions = []
        for file in self.plan_dir.glob("plan_v*.md"):
            match = re.search(r'plan_v(.+)\.md', file.name)
            if match:
                versions.append(match.group(1))
        
        return sorted(versions, key=self.version_key)
    
    def version_key(self, version: str) -> Tuple[int, ...]:
        """版本号排序键"""
        parts = version.replace('v', '').split('.')
        return tuple(int(part) for part in parts)
    
    def get_current_version(self) -> Optional[str]:
        """获取当前版本"""
        current_link = self.plan_dir / "current"
        if current_link.exists():
            target = os.readlink(str(current_link))
            match = re.search(r'plan_v(.+)\.md', target)
            if match:
                return match.group(1)
        return None
    
    def revert_to_version(self, target_version: str) -> bool:
        """回退到指定版本"""
        versions = self.list_versions()
        
        if target_version not in versions:
            print(f"❌ 版本不存在: v{target_version}")
            print(f"   可用版本: {', '.join(versions)}")
            return False
        
        # 读取目标版本内容
        version_file = self.plan_dir / f"plan_v{target_version}.md"
        if not version_file.exists():
            print(f"❌ 版本文件不存在: {version_file}")
            return False
        
        # 更新当前版本软链接
        current_link = self.plan_dir / "current"
        if current_link.exists():
            current_link.unlink()
        
        import os
        os.symlink(f"plan_v{target_version}.md", str(current_link))
        
        print(f"✅ 已回退到版本: v{target_version}")
        
        # 记录回退操作
        self.record_change(
            target_version,
            f"回退到版本 v{target_version}\n\n原因: 功能实现需要更新方案"
        )
        
        return True
    
    def get_version_content(self, version: str) -> Optional[str]:
        """获取指定版本的内容"""
        version_file = self.plan_dir / f"plan_v{version}.md"
        if version_file.exists():
            with open(version_file, 'r', encoding='utf-8') as f:
                return f.read()
        return None

def example_usage():
    """使用示例"""
    print("=" * 60)
    print("Git版本控制工具示例")
    print("=" * 60)
    
    # 1. 初始化Git
    git_manager = GitCommitManager(".")
    if not git_manager.check_git_initialized():
        git_manager.initialize_git()
    
    # 2. 创建功能分支
    feature_id = "F-1.1"
    git_manager.create_feature_branch(feature_id)
    
    # 3. 提交功能实现
    changes = [
        "添加用户登录API端点",
        "实现JWT token生成和验证",
        "添加登录表单验证",
        "使用测试账号: testuser/testpassword123"
    ]
    
    git_manager.commit_feature(
        feature_id=feature_id,
        feature_name="实现用户登录功能",
        changes=changes,
        test_result="✅ 通过",
        version="v0.1.0"
    )
    
    # 4. 合并到main
    git_manager.merge_to_main(feature_id)
    
    # 5. Plan版本管理
    plan_manager = PlanVersionManager(".")
    plan_manager.setup_plan_structure()
    
    # 保存Plan版本
    plan_content = "# 项目计划 v1.0.0\n\n这是初始计划..."
    plan_manager.save_plan_version(
        plan_content=plan_content,
        version="1.0.0",
        change_reason="初始计划创建"
    )
    
    # 列出所有版本
    versions = plan_manager.list_versions()
    print(f"📋 Plan版本: {', '.join(versions)}")
    
    # 回退到之前版本
    if len(versions) > 1:
        plan_manager.revert_to_version(versions[0])
    
    print("\n" + "=" * 60)
    print("示例完成")
    print("=" * 60)

if __name__ == "__main__":
    example_usage()