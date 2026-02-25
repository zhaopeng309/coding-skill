#!/usr/bin/env python3
"""
Plan.md版本管理器
用于管理Plan.md的层级版本和变更记录
"""

import os
import sys
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import re
import json

class PlanManager:
    """Plan.md管理器"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).absolute()
        self.plan_dir = self.project_path / "plan"
        self.setup_structure()
    
    def setup_structure(self):
        """设置Plan目录结构"""
        # 创建plan目录（如果不存在）
        self.plan_dir.mkdir(exist_ok=True)
        
        # 创建子目录
        subdirs = ["versions", "changes", "commits", "features", "reviews"]
        for subdir in subdirs:
            (self.plan_dir / subdir).mkdir(exist_ok=True)
        
        # 创建README
        readme_path = self.plan_dir / "README.md"
        if not readme_path.exists():
            self.create_readme()
    
    def create_readme(self):
        """创建Plan目录README"""
        content = """# Plan 目录说明

## 目录结构

```
plan/
├── current -> plan_v1.0.0.md          # 当前版本软链接
├── versions/                          # 所有版本文件
│   ├── plan_v1.0.0.md                # 版本1.0.0
│   ├── plan_v1.0.1.md                # 版本1.0.1
│   └── ...
├── changes/                           # 变更记录
│   ├── change_20260224_v1.0.1.md     # 版本变更记录
│   └── ...
├── commits/                           # 提交记录
│   ├── commit_20260224_F-1.1.md      # 功能提交记录
│   └── ...
├── features/                          # 功能详细设计
│   ├── F-1.1_user_login.md           # 功能1.1详细设计
│   └── ...
└── reviews/                           # 评审记录
    ├── review_20260224_v1.0.0.md     # 版本1.0.0评审
    └── ...
```

## 版本管理规则

### 版本号规范
- 主版本 (v1.0.0): 重大架构变更
- 次版本 (v1.1.0): 功能增加，向下兼容
- 修订版本 (v1.0.1): Bug修复，文档更新

### 变更记录
每次Plan更新必须：
1. 创建新版本文件
2. 记录变更原因
3. 更新软链接
4. 通知相关人员

### 回退流程
如果需要回退到之前版本：
```bash
# 查看所有版本
ls plan/versions/plan_v*.md

# 回退到v1.0.0
rm plan/current
ln -s versions/plan_v1.0.0.md plan/current
```

## 使用流程

1. **初始创建**: 创建plan_v1.0.0.md，用户批准
2. **功能实现**: 每个功能完成后更新Plan
3. **版本更新**: 重大变更时创建新版本
4. **变更记录**: 每次更新记录原因
5. **版本回退**: 需要时回退到之前版本

## 联系信息

- 项目负责人: [姓名]
- 技术负责人: [姓名]
- 更新记录: 查看changes/目录
"""
        
        with open(self.plan_dir / "README.md", 'w', encoding='utf-8') as f:
            f.write(content)
    
    def create_initial_plan(self, plan_content: str, version: str = "1.0.0") -> bool:
        """创建初始Plan"""
        # 保存版本文件
        version_file = self.plan_dir / "versions" / f"plan_v{version}.md"
        with open(version_file, 'w', encoding='utf-8') as f:
            f.write(plan_content)
        
        # 创建当前版本软链接
        self.update_current_version(version)
        
        # 记录初始创建
        self.record_change(
            version=version,
            reason="初始Plan创建",
            changes=["创建初始项目计划"],
            affected_features=[]
        )
        
        print(f"✅ 初始Plan创建: v{version}")
        return True
    
    def update_current_version(self, version: str):
        """更新当前版本软链接"""
        current_link = self.plan_dir / "current"
        
        # 移除旧链接（如果存在）
        if current_link.exists():
            if current_link.is_symlink():
                current_link.unlink()
            else:
                # 如果是文件而不是软链接，重命名
                current_link.rename(self.plan_dir / "current_backup.md")
        
        # 创建新软链接
        target = f"versions/plan_v{version}.md"
        os.symlink(target, str(current_link))
        
        print(f"✅ 当前版本更新: v{version}")
    
    def create_new_version(self, new_content: str, new_version: str,
                          change_reason: str, changes: List[str],
                          affected_features: List[str]) -> bool:
        """创建新版本"""
        # 检查版本号格式
        if not re.match(r'^\d+\.\d+\.\d+$', new_version):
            print(f"❌ 版本号格式错误: {new_version}")
            print("   正确格式: x.y.z (如 1.0.0, 1.1.0)")
            return False
        
        # 获取当前版本
        current_version = self.get_current_version()
        if not current_version:
            print("❌ 无法获取当前版本")
            return False
        
        # 保存新版本
        version_file = self.plan_dir / "versions" / f"plan_v{new_version}.md"
        with open(version_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        # 更新当前版本
        self.update_current_version(new_version)
        
        # 记录变更
        self.record_change(
            version=new_version,
            reason=change_reason,
            changes=changes,
            affected_features=affected_features,
            previous_version=current_version
        )
        
        print(f"✅ 新版本创建: v{new_version}")
        print(f"   变更原因: {change_reason}")
        return True
    
    def record_change(self, version: str, reason: str, changes: List[str],
                     affected_features: List[str], previous_version: str = None):
        """记录变更"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        change_file = self.plan_dir / "changes" / f"change_{timestamp}_v{version}.md"
        
        with open(change_file, 'w', encoding='utf-8') as f:
            f.write(f"# Plan变更记录: v{version}\n\n")
            f.write(f"**变更时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            if previous_version:
                f.write(f"**上一版本**: v{previous_version}\n\n")
            
            f.write("## 变更原因\n\n")
            f.write(f"{reason}\n\n")
            
            f.write("## 具体变更\n\n")
            for change in changes:
                f.write(f"- {change}\n")
            f.write("\n")
            
            if affected_features:
                f.write("## 影响的功能\n\n")
                for feature in affected_features:
                    f.write(f"- {feature}\n")
                f.write("\n")
            
            f.write("## 操作清单\n\n")
            f.write("- [ ] 更新相关功能实现\n")
            f.write("- [ ] 更新测试用例\n")
            f.write("- [ ] 通知开发团队\n")
            f.write("- [ ] 更新项目文档\n")
    
    def get_current_version(self) -> Optional[str]:
        """获取当前版本"""
        current_link = self.plan_dir / "current"
        
        if current_link.exists() and current_link.is_symlink():
            target = os.readlink(str(current_link))
            match = re.search(r'plan_v(.+)\.md', target)
            if match:
                return match.group(1)
        
        # 如果没有软链接，查找最新版本
        versions = self.list_versions()
        if versions:
            return versions[-1]
        
        return None
    
    def list_versions(self) -> List[str]:
        """列出所有版本"""
        versions = []
        version_dir = self.plan_dir / "versions"
        
        for file in version_dir.glob("plan_v*.md"):
            match = re.search(r'plan_v(.+)\.md', file.name)
            if match:
                versions.append(match.group(1))
        
        # 排序版本号
        return sorted(versions, key=self.version_key)
    
    def version_key(self, version: str) -> Tuple[int, ...]:
        """版本号排序键"""
        parts = version.split('.')
        return tuple(int(part) for part in parts)
    
    def revert_to_version(self, target_version: str, reason: str = "") -> bool:
        """回退到指定版本"""
        versions = self.list_versions()
        
        if target_version not in versions:
            print(f"❌ 版本不存在: v{target_version}")
            print(f"   可用版本: {', '.join(versions)}")
            return False
        
        current_version = self.get_current_version()
        
        # 更新当前版本
        self.update_current_version(target_version)
        
        # 记录回退
        if not reason:
            reason = f"回退到版本 v{target_version}"
        
        self.record_change(
            version=target_version,
            reason=reason,
            changes=[f"从 v{current_version} 回退到 v{target_version}"],
            affected_features=["所有未完成的功能"],
            previous_version=current_version
        )
        
        print(f"✅ 已回退到版本: v{target_version}")
        if current_version:
            print(f"   从: v{current_version}")
        print(f"   原因: {reason}")
        
        return True
    
    def get_version_content(self, version: str) -> Optional[str]:
        """获取指定版本内容"""
        version_file = self.plan_dir / "versions" / f"plan_v{version}.md"
        if version_file.exists():
            with open(version_file, 'r', encoding='utf-8') as f:
                return f.read()
        return None
    
    def get_current_content(self) -> Optional[str]:
        """获取当前版本内容"""
        current_version = self.get_current_version()
        if current_version:
            return self.get_version_content(current_version)
        return None
    
    def compare_versions(self, version1: str, version2: str) -> Dict:
        """比较两个版本"""
        content1 = self.get_version_content(version1)
        content2 = self.get_version_content(version2)
        
        if not content1 or not content2:
            return {"error": "版本不存在"}
        
        # 简单的行级比较
        lines1 = content1.split('\n')
        lines2 = content2.split('\n')
        
        added = [line for line in lines2 if line not in lines1]
        removed = [line for line in lines1 if line not in lines2]
        
        return {
            "version1": version1,
            "version2": version2,
            "added_lines": added,
            "removed_lines": removed,
            "total_changes": len(added) + len(removed)
        }
    
    def create_feature_design(self, feature_id: str, feature_name: str,
                            design_content: str) -> bool:
        """创建功能详细设计"""
        feature_file = self.plan_dir / "features" / f"{feature_id}_{feature_name}.md"
        
        with open(feature_file, 'w', encoding='utf-8') as f:
            f.write(f"# 功能详细设计: {feature_id} - {feature_name}\n\n")
            f.write(f"**功能ID**: {feature_id}\n")
            f.write(f"**功能名称**: {feature_name}\n")
            f.write(f"**创建时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("## 设计内容\n\n")
            f.write(design_content)
        
        print(f"✅ 功能设计创建: {feature_id}")
        return True
    
    def record_review(self, version: str, reviewer: str, comments: List[str],
                     status: str = "approved") -> bool:
        """记录评审结果"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        review_file = self.plan_dir / "reviews" / f"review_{timestamp}_v{version}.md"
        
        with open(review_file, 'w', encoding='utf-8') as f:
            f.write(f"# Plan评审记录: v{version}\n\n")
            f.write(f"**评审时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"**评审人**: {reviewer}\n")
            f.write(f"**评审状态**: {status}\n\n")
            
            f.write("## 评审意见\n\n")
            for i, comment in enumerate(comments, 1):
                f.write(f"{i}. {comment}\n")
            f.write("\n")
            
            f.write("## 结论\n\n")
            if status == "approved":
                f.write("✅ 批准通过，可以开始实施。\n")
            elif status == "rejected":
                f.write("❌ 未通过，需要修改。\n")
            else:
                f.write("⚠️  有条件通过，需要修改部分内容。\n")
        
        print(f"✅ 评审记录保存: v{version} - {status}")
        return True

def example_usage():
    """使用示例"""
    print("=" * 60)
    print("Plan版本管理器示例")
    print("=" * 60)
    
    manager = PlanManager(".")
    
    # 1. 创建初始Plan
    initial_plan = """# 项目计划 v1.0.0

## 项目概述
这是一个示例项目。

## 功能列表
- F-1.1: 用户登录
- F-1.2: 用户注册
"""
    
    manager.create_initial_plan(initial_plan, "1.0.0")
    
    # 2. 创建新版本
    new_plan = """# 项目计划 v1.1.0

## 项目概述
这是一个示例项目。

## 功能列表
- F-1.1: 用户登录
- F-1.2: 用户注册
- F-2.1: 文件上传（新增）
"""
    
    manager.create_new_version(
        new_content=new_plan,
        new_version="1.1.0",
        change_reason="新增文件上传功能",
        changes=["添加F-2.1文件上传功能", "更新功能优先级"],
        affected_features=["F-2.1"]
    )
    
    # 3. 列出所有版本
    versions = manager.list_versions()
    print(f"📋 所有版本: {', '.join(versions)}")
    
    # 4. 获取当前版本
    current = manager.get_current_version()
    print(f"📄 当前版本: v{current}")
    
    # 5. 回退到之前版本
    if len(versions) > 1:
        manager.revert_to_version(
            target_version=versions[0],
            reason="文件上传功能需要重新设计"
        )
    
    # 6. 创建功能详细设计
    manager.create_feature_design(
        feature_id="F-1.1",
        feature_name="用户登录",
        design_content="## 功能描述\n用户通过邮箱和密码登录系统。\n\n## API设计\nPOST /api/auth/login"
    )
    
    # 7. 记录评审
    manager.record_review(
        version="1.0.0",
        reviewer="testuser",
        comments=["计划完整", "时间估算合理", "技术方案可行"],
        status="approved"
    )
    
    print("\n" + "=" * 60)
    print("示例完成")
    print("=" * 60)

if __name__ == "__main__":
    example_usage()