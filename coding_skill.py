#!/usr/bin/env python3
"""
Coding Skill - Claude Code 技能包装器
提供统一的命令行接口调用所有Coding Skill工具
"""

import sys
import os
import argparse
from pathlib import Path

# 添加当前目录到Python路径，以便导入模块
sys.path.insert(0, str(Path(__file__).parent))

def run_env_check(args):
    """运行环境检查"""
    from env_check import main as env_check_main
    env_check_main()

def run_git_tools(args):
    """运行Git工具"""
    from git_tools import GitCommitManager, PlanVersionManager

    if args.action == 'init':
        manager = GitCommitManager(args.project_path)
        manager.initialize_git()
    elif args.action == 'commit':
        manager = GitCommitManager(args.project_path)
        changes = args.changes.split(',') if args.changes else []
        manager.commit_feature(
            feature_id=args.feature_id,
            feature_name=args.feature_name,
            changes=changes,
            test_result=args.test_result or "✅ 通过",
            version=args.version
        )
    elif args.action == 'merge':
        manager = GitCommitManager(args.project_path)
        manager.merge_to_main(args.feature_id)
    else:
        print(f"未知的Git工具动作: {args.action}")

def run_plan_manager(args):
    """运行Plan管理器"""
    from plan_manager import PlanManager

    manager = PlanManager(args.project_path)

    if args.action == 'init':
        manager.setup_structure()
    elif args.action == 'create':
        if not args.content_file:
            print("错误: 需要指定 --content-file 参数")
            return

        with open(args.content_file, 'r', encoding='utf-8') as f:
            content = f.read()

        manager.create_new_version(
            new_content=content,
            new_version=args.version,
            change_reason=args.reason or "",
            changes=args.changes.split(',') if args.changes else [],
            affected_features=args.affected.split(',') if args.affected else []
        )
    elif args.action == 'revert':
        manager.revert_to_version(
            target_version=args.version,
            reason=args.reason or ""
        )
    elif args.action == 'list':
        versions = manager.list_versions()
        print(f"可用Plan版本: {', '.join(versions)}")
    else:
        print(f"未知的Plan管理器动作: {args.action}")

def run_test_account_example(args):
    """运行测试账号示例"""
    from test_account_example import example_usage
    example_usage()

def run_full_example(args):
    """运行完整示例"""
    from full_example import setup_example_project
    setup_example_project()

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='Coding Skill - Claude Code 技能包装器',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s env-check                          # 环境检查
  %(prog)s git-tools commit --feature F-1.1   # 提交功能
  %(prog)s plan-manager list                  # 列出Plan版本
  %(prog)s test-account                       # 测试账号示例
  %(prog)s full-example                       # 完整示例
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # env-check 命令
    env_parser = subparsers.add_parser('env-check', help='环境检查')

    # git-tools 命令
    git_parser = subparsers.add_parser('git-tools', help='Git工具')
    git_parser.add_argument('action', choices=['init', 'commit', 'merge'], help='动作')
    git_parser.add_argument('--project-path', default='.', help='项目路径')
    git_parser.add_argument('--feature-id', help='功能ID (用于commit/merge)')
    git_parser.add_argument('--feature-name', help='功能名称 (用于commit)')
    git_parser.add_argument('--changes', help='变更描述，逗号分隔 (用于commit)')
    git_parser.add_argument('--test-result', help='测试结果 (用于commit)')
    git_parser.add_argument('--version', help='版本号 (用于commit)')

    # plan-manager 命令
    plan_parser = subparsers.add_parser('plan-manager', help='Plan管理器')
    plan_parser.add_argument('action', choices=['init', 'create', 'revert', 'list'], help='动作')
    plan_parser.add_argument('--project-path', default='.', help='项目路径')
    plan_parser.add_argument('--version', help='版本号 (用于create/revert)')
    plan_parser.add_argument('--reason', help='变更原因 (用于create/revert)')
    plan_parser.add_argument('--changes', help='变更列表，逗号分隔 (用于create)')
    plan_parser.add_argument('--affected', help='影响的功能，逗号分隔 (用于create)')
    plan_parser.add_argument('--content-file', help='Plan内容文件 (用于create)')

    # test-account 命令
    subparsers.add_parser('test-account', help='测试账号示例')

    # full-example 命令
    subparsers.add_parser('full-example', help='完整示例')

    # 如果没有参数，显示帮助
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    # 根据命令调用相应函数
    if args.command == 'env-check':
        run_env_check(args)
    elif args.command == 'git-tools':
        run_git_tools(args)
    elif args.command == 'plan-manager':
        run_plan_manager(args)
    elif args.command == 'test-account':
        run_test_account_example(args)
    elif args.command == 'full-example':
        run_full_example(args)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    # 设置Claude Code环境变量
    os.environ['CLAUDE_CODE'] = '1'

    try:
        main()
    except KeyboardInterrupt:
        print("\n操作被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)