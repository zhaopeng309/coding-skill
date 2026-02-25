# Coding Skill - Claude Code 集成指南

## 概述

此文档说明如何将 Coding Skill 集成到 Claude Code 环境中，使其可以通过 Claude Code 的 Skill 工具调用。

## 集成方式

### 方式1: 作为独立技能使用

将整个 `coding-skill` 目录复制到 Claude Code 的技能目录：

```bash
# 假设 Claude Code 技能目录为 ~/.claude/skills/
cp -r /path/to/coding-skill ~/.claude/skills/
```

然后在 Claude Code 中通过 Skill 工具调用：

```bash
# 使用 Skill 工具调用
Skill coding-skill env-check
# 或
Skill coding-skill git-tools commit --feature-id F-1.1 --feature-name "功能名称" --changes "变更1,变更2"
```

### 方式2: 作为 Python 模块使用

将 `coding-skill` 目录添加到 Python 路径，然后直接调用包装器：

```bash
# 设置环境变量
export CODING_SKILL_PATH=/path/to/coding-skill
export PYTHONPATH=$CODING_SKILL_PATH:$PYTHONPATH

# 直接调用
python $CODING_SKILL_PATH/coding_skill.py env-check
```

### 方式3: 在 Claude Code 代理中集成

在 Claude Code 代理配置中添加对 Coding Skill 的支持：

```json
{
  "skills": {
    "coding-skill": {
      "path": "/path/to/coding-skill",
      "enabled": true,
      "auto_load": true
    }
  }
}
```

## 技能命令参考

### 环境检查
```bash
python coding_skill.py env-check
# 或
Skill coding-skill env-check
```

### Git 工具
```bash
# 初始化 Git
python coding_skill.py git-tools init

# 提交功能
python coding_skill.py git-tools commit \
  --feature-id F-1.1 \
  --feature-name "用户登录功能" \
  --changes "添加登录API,实现JWT验证,编写测试" \
  --test-result "✅ 通过" \
  --version "v0.1.0"

# 合并到 main
python coding_skill.py git-tools merge --feature-id F-1.1
```

### Plan 管理器
```bash
# 初始化 Plan 目录
python coding_skill.py plan-manager init

# 创建新版本
python coding_skill.py plan-manager create \
  --version "1.1.0" \
  --reason "新增文件上传功能" \
  --changes "添加F-2.1功能,更新优先级" \
  --affected "F-2.1" \
  --content-file plan.md

# 回退版本
python coding_skill.py plan-manager revert \
  --version "1.0.0" \
  --reason "需要重新设计"

# 列出所有版本
python coding_skill.py plan-manager list
```

### 测试账号示例
```bash
python coding_skill.py test-account
```

### 完整示例
```bash
python coding_skill.py full-example
```

## Claude Code 环境适配

Coding Skill 已经过修改以适配 Claude Code 环境：

### 1. 虚拟环境检查
- 检测 `CLAUDE_CODE` 环境变量时跳过虚拟环境检查
- 支持 Conda 环境（检测 `CONDA_PREFIX` 和 `CONDA_DEFAULT_ENV`）
- 在非交互式环境中自动处理

### 2. 非交互式支持
- 移除交互式输入依赖
- 自动检测非交互式环境（`sys.stdin.isatty()`）
- 在 Claude Code 环境中自动执行默认操作

### 3. 项目结构检查
- 环境检查工具现在更灵活
- 可配置的项目结构要求
- 适用于不同项目类型

### 4. Git 工具集成
- 使用标准 Git 命令，兼容 Claude Code 环境
- 提供统一的提交信息格式
- 支持功能分支工作流

## 配置

### 环境变量
```bash
# 设置 Claude Code 环境标识
export CLAUDE_CODE=1

# 设置测试账号（可选）
export TEST_USERNAME=testuser
export TEST_PASSWORD=testpassword123
export TEST_EMAIL=testuser@example.com

# 设置项目路径
export CODING_SKILL_PROJECT_PATH=/path/to/your/project
```

### 配置文件
`skill.json` 文件定义了技能的命令和参数结构，Claude Code 可以解析此文件以提供命令补全和帮助。

## 使用示例

### 在 Claude Code 对话中使用
```
用户: 请帮我检查项目环境
助手: 我将运行 Coding Skill 的环境检查工具
助手: Skill coding-skill env-check --project-path /path/to/project
```

### 在新项目中初始化
```
用户: 我想开始一个新项目
助手: 首先让我帮您创建项目计划和初始化环境
助手: Skill coding-skill plan-manager init --project-path /path/to/new-project
助手: Skill coding-skill git-tools init --project-path /path/to/new-project
```

### 功能开发流程
```
1. 创建功能分支: git checkout -b feature/F-1.1
2. 实现功能并测试
3. 提交功能: Skill coding-skill git-tools commit --feature-id F-1.1 ...
4. 合并到 main: Skill coding-skill git-tools merge --feature-id F-1.1
5. 更新 Plan: Skill coding-skill plan-manager create ...
```

## 故障排除

### 常见问题

#### 1. 虚拟环境检查失败
- 确保已激活虚拟环境或 Conda 环境
- 设置 `CLAUDE_CODE=1` 环境变量跳过检查
- 使用 `source /usr/local/Anaconda3/bin/activate gpgpu` 激活 Conda 环境

#### 2. Git 命令失败
- 确保已安装 Git 并配置用户信息
- 检查项目路径是否正确
- 确保有足够的权限

#### 3. 导入错误
- 确保 Python 路径包含 `coding-skill` 目录
- 检查依赖是否已安装：`pip install fastapi uvicorn pydantic pytest requests`
- 在 Conda 环境中安装依赖

#### 4. 权限错误
- 确保对项目目录有读写权限
- 检查 `.git` 目录权限
- 在必要时使用 `sudo`（谨慎使用）

## 开发与扩展

### 添加新功能
1. 在相应的工具模块中添加函数
2. 在 `coding_skill.py` 中添加命令处理
3. 在 `skill.json` 中更新命令定义
4. 测试新功能

### 自定义配置
修改 `config.yaml`（如果存在）或创建自己的配置文件来调整技能行为。

## 支持

- 查看详细文档: `README.md`, `SKILL.md`
- 运行示例: `python full_example.py`
- 环境检查: `python env_check.py`

## 更新日志

### v1.0.0 (初始版本)
- 创建 Claude Code 技能包装器
- 适配 Claude Code 环境
- 提供统一的命令行接口
- 创建技能定义文件

---

**注意**: 此技能设计用于强制实施开发最佳实践。使用前请确保理解其原则和限制。