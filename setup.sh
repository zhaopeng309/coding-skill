#!/bin/bash
# Coding Skill 安装和设置脚本

set -e

echo "========================================="
echo "    Coding Skill 安装脚本"
echo "========================================="

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$SCRIPT_DIR"

echo "📁 技能目录: $SKILL_DIR"

# 检查Python
echo -n "🔍 检查Python..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ 未找到Python，请先安装Python 3.8+"
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
echo " ✅ $PYTHON_CMD $PYTHON_VERSION"

# 检查Git
echo -n "🔍 检查Git..."
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version | awk '{print $3}')
    echo " ✅ $GIT_VERSION"
else
    echo "⚠️  未找到Git，部分功能可能受限"
fi

# 创建虚拟环境（可选）
read -p "是否创建虚拟环境？(y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🔧 创建虚拟环境..."
    $PYTHON_CMD -m venv "$SKILL_DIR/venv"
    
    if [[ "$OSTYPE" == "linux-gnu"* ]] || [[ "$OSTYPE" == "darwin"* ]]; then
        source "$SKILL_DIR/venv/bin/activate"
    else
        source "$SKILL_DIR/venv/Scripts/activate"
    fi
    
    echo "✅ 虚拟环境已创建并激活"
fi

# 安装依赖
echo "📦 安装Python依赖..."
$PYTHON_CMD -m pip install --upgrade pip
$PYTHON_CMD -m pip install fastapi uvicorn pydantic pytest requests pyyaml

# 设置执行权限
echo "🔧 设置执行权限..."
chmod +x "$SKILL_DIR/env_check.py"
chmod +x "$SKILL_DIR/git_tools.py"
chmod +x "$SKILL_DIR/plan_manager.py"

# 创建配置文件
echo "📝 创建配置文件..."
if [[ ! -f "$SKILL_DIR/config.yaml" ]]; then
    cat > "$SKILL_DIR/config.yaml" << EOF
# Coding Skill 配置
version: "1.0.0"

# 测试账号配置
test_account:
  username: "testuser"
  password: "testpassword123"
  email: "testuser@example.com"

# 默认配置
defaults:
  python_cmd: "$PYTHON_CMD"
  git_cmd: "git"
  plan_dir: "plan"
  features_dir: "features"

# 工具配置
tools:
  env_check:
    strict_mode: false
    auto_fix: true
  
  git_tools:
    commit_template: "feat({feature_id}): {feature_name}"
    version_prefix: "v"
  
  plan_manager:
    version_format: "x.y.z"
    keep_versions: 10
EOF
    echo "✅ 配置文件创建: $SKILL_DIR/config.yaml"
fi

# 创建示例项目
read -p "是否创建示例项目？(y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🚀 创建示例项目..."
    EXAMPLE_DIR="$SKILL_DIR/example_project"
    
    if [[ -d "$EXAMPLE_DIR" ]]; then
        rm -rf "$EXAMPLE_DIR"
    fi
    
    mkdir -p "$EXAMPLE_DIR"
    cd "$EXAMPLE_DIR"
    
    # 运行完整示例
    $PYTHON_CMD "$SKILL_DIR/full_example.py"
    
    echo "✅ 示例项目创建: $EXAMPLE_DIR"
fi

# 创建别名
read -p "是否创建命令行别名？(y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    SHELL_RC=""
    if [[ "$SHELL" == *"zsh"* ]]; then
        SHELL_RC="$HOME/.zshrc"
    else
        SHELL_RC="$HOME/.bashrc"
    fi
    
    if [[ -f "$SHELL_RC" ]]; then
        echo "🔗 添加到 $SHELL_RC"
        
        cat >> "$SHELL_RC" << EOF

# Coding Skill 别名
export CODING_SKILL_PATH="$SKILL_DIR"
alias coding-check="python $SKILL_DIR/env_check.py"
alias coding-plan="python $SKILL_DIR/plan_manager.py"
alias coding-git="python $SKILL_DIR/git_tools.py"
alias coding-example="cd $SKILL_DIR/example_project"
EOF
        
        echo "✅ 别名已添加，请运行: source $SHELL_RC"
    else
        echo "⚠️  未找到shell配置文件"
    fi
fi

# 验证安装
echo "🧪 验证安装..."
cd "$SKILL_DIR"
$PYTHON_CMD env_check.py --check-only

echo ""
echo "========================================="
echo "    Coding Skill 安装完成！"
echo "========================================="
echo ""
echo "📚 可用资源:"
echo "  📖 文档: $SKILL_DIR/README.md"
echo "  🚀 快速指南: $SKILL_DIR/QUICK_GUIDE.md"
echo "  🔧 安装指南: $SKILL_DIR/INSTALL.md"
echo "  💡 完整技能: $SKILL_DIR/SKILL.md"
echo ""
echo "🛠️  可用工具:"
echo "  python $SKILL_DIR/env_check.py      # 环境检查"
echo "  python $SKILL_DIR/git_tools.py      # Git提交"
echo "  python $SKILL_DIR/plan_manager.py   # Plan管理"
echo "  python $SKILL_DIR/full_example.py   # 完整示例"
echo ""
echo "🎯 开始使用:"
echo "  1. 阅读 README.md 了解功能"
echo "  2. 运行完整示例学习流程"
echo "  3. 应用到你的项目"
echo ""
echo "Happy Coding! 🎉"