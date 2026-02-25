# Coding Skill 安装指南

## 📦 安装方式

### 方式1: 直接复制（推荐）
```bash
# 复制到你的工具目录
cp -r /path/to/coding-skill /your/tools/directory/

# 或使用Git克隆
git clone https://github.com/yourusername/coding-skill.git
```

### 方式2: 作为OpenClaw技能安装
```bash
# 复制到OpenClaw技能目录
cp -r coding-skill ~/.openclaw/skills/

# 或创建软链接
ln -s /path/to/coding-skill ~/.openclaw/skills/coding-skill
```

## 🔧 环境要求

### 系统要求
- **Python**: 3.8+
- **Git**: 2.20+
- **操作系统**: Linux, macOS, Windows (WSL)

### Python依赖
```bash
# 主要依赖（通常已安装）
pip install fastapi uvicorn pydantic pytest

# 可选依赖
pip install requests aiohttp pyyaml
```

## 🚀 快速配置

### 1. 设置环境变量（可选）
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
export CODING_SKILL_PATH="/path/to/coding-skill"
export TEST_USERNAME="testuser"
export TEST_PASSWORD="testpassword123"
```

### 2. 创建别名（可选）
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
alias coding-check="python /path/to/coding-skill/env_check.py"
alias coding-plan="python /path/to/coding-skill/plan_manager.py"
alias coding-git="python /path/to/coding-skill/git_tools.py"
```

### 3. 验证安装
```bash
cd /path/to/coding-skill
python env_check.py  # 检查环境
python full_example.py  # 运行完整示例
```

## 📁 目录结构说明

```
coding-skill/
├── README.md          # 主文档
├── INSTALL.md         # 本安装指南
├── SKILL.md           # 完整技能说明
├── plan_template.md   # Plan.md模板
├── QUICK_GUIDE.md     # 快速使用指南
├── env_check.py       # 环境检查工具
├── test_account_example.py  # 测试账号示例
├── git_tools.py       # Git版本控制工具
├── plan_manager.py    # Plan版本管理器
└── full_example.py    # 完整示例项目
```

## 🔍 工具功能概览

| 工具文件 | 功能 | 使用命令 |
|----------|------|----------|
| `env_check.py` | 环境验证 | `python env_check.py` |
| `git_tools.py` | Git提交管理 | `python git_tools.py --help` |
| `plan_manager.py` | Plan版本管理 | `python plan_manager.py --init` |
| `test_account_example.py` | 权限测试示例 | `python test_account_example.py` |
| `full_example.py` | 完整示例 | `python full_example.py` |

## 🎯 应用到新项目

### 步骤1: 创建项目
```bash
mkdir my-new-project
cd my-new-project
```

### 步骤2: 使用Coding Skill
```bash
# 1. 创建Plan
cp /path/to/coding-skill/plan_template.md plan.md
# 编辑plan.md

# 2. 检查环境
python /path/to/coding-skill/env_check.py

# 3. 初始化Git
git init

# 4. 设置Plan目录
python /path/to/coding-skill/plan_manager.py --init
```

### 步骤3: 开始开发
```bash
# 创建功能分支
git checkout -b feature/F-1.1

# 实现功能...

# 提交功能
python /path/to/coding-skill/git_tools.py \
  --feature F-1.1 \
  --name "功能名称" \
  --changes "变更1,变更2"
```

## ⚙️ 配置选项

### 命令行参数
```bash
# env_check.py
python env_check.py --strict  # 严格模式
python env_check.py --fix     # 自动修复问题

# git_tools.py
python git_tools.py --feature F-1.1 --name "功能名"
python git_tools.py --merge   # 合并到main

# plan_manager.py
python plan_manager.py --init      # 初始化
python plan_manager.py --version 1.1.0 --reason "变更"
python plan_manager.py --revert 1.0.0
```

### 环境变量配置
```bash
# 项目根目录的 .env 文件
TEST_USERNAME=testuser
TEST_PASSWORD=testpassword123
TEST_EMAIL=testuser@example.com
API_BASE_URL=http://localhost:8080
DEBUG=true
```

## 🔄 更新与维护

### 更新Coding Skill
```bash
# 如果使用Git
cd /path/to/coding-skill
git pull origin main

# 如果直接复制
cp -r /new/version/coding-skill /path/to/
```

### 备份配置
```bash
# 备份你的项目配置
tar -czf coding-skill-backup.tar.gz /path/to/coding-skill
```

## 🚨 故障排除

### 常见问题

#### 1. Python版本问题
```bash
# 检查Python版本
python --version

# 如果版本过低，使用Python3
python3 env_check.py
```

#### 2. 虚拟环境问题
```bash
# 检查是否在虚拟环境中
echo $VIRTUAL_ENV

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

#### 3. Git未初始化
```bash
# 检查Git状态
git status

# 初始化Git
git init
```

#### 4. 权限问题
```bash
# 检查文件权限
ls -la env_check.py

# 添加执行权限
chmod +x env_check.py
```

### 获取帮助
```bash
# 查看工具帮助
python env_check.py --help
python git_tools.py --help
python plan_manager.py --help

# 查看示例
python full_example.py
```

## 📞 支持

### 文档资源
- **README.md**: 完整功能说明
- **QUICK_GUIDE.md**: 快速使用指南
- **SKILL.md**: 详细技能说明
- **示例代码**: 实际应用演示

### 问题反馈
1. 检查环境配置是否正确
2. 运行环境检查工具
3. 查看示例项目
4. 参考常见问题解答

### 联系方式
- **GitHub Issues**: [项目地址]/issues
- **文档更新**: 参考现有格式
- **贡献指南**: 欢迎Pull Request

## 🎉 完成安装

安装完成后，你可以：

1. ✅ 使用 `env_check.py` 验证环境
2. ✅ 使用 `plan_template.md` 创建项目计划
3. ✅ 使用 `git_tools.py` 规范Git提交
4. ✅ 使用 `plan_manager.py` 管理Plan版本
5. ✅ 参考 `full_example.py` 学习完整流程

**现在开始享受高质量的开发体验吧！**