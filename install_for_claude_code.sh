#!/bin/bash
# Coding Skill - Claude Code 安装脚本

set -e

echo "========================================="
echo "    Coding Skill Claude Code 安装脚本"
echo "========================================="

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$SCRIPT_DIR"

echo "📁 技能目录: $SKILL_DIR"

# 可能的 Claude Code 技能目录
CLAUDE_SKILL_DIRS=(
    "$HOME/.claude/skills"
    "$HOME/.config/claude-code/skills"
    "/opt/claude-code/skills"
    "/usr/local/share/claude-code/skills"
)

TARGET_DIR=""

# 查找存在的目录
for dir in "${CLAUDE_SKILL_DIRS[@]}"; do
    if [[ -d "$dir" ]]; then
        TARGET_DIR="$dir"
        echo "✅ 找到 Claude Code 技能目录: $dir"
        break
    fi
done

# 如果没有找到，使用第一个目录
if [[ -z "$TARGET_DIR" ]]; then
    TARGET_DIR="${CLAUDE_SKILL_DIRS[0]}"
    echo "⚠️  未找到现有 Claude Code 技能目录，将创建: $TARGET_DIR"
fi

# 创建目标目录
mkdir -p "$TARGET_DIR"

# 复制技能
SKILL_NAME="coding-skill"
TARGET_SKILL_DIR="$TARGET_DIR/$SKILL_NAME"

echo "📦 复制技能到: $TARGET_SKILL_DIR"

if [[ -d "$TARGET_SKILL_DIR" ]]; then
    echo "⚠️  技能已存在，备份原有版本..."
    BACKUP_DIR="$TARGET_SKILL_DIR.backup.$(date +%Y%m%d_%H%M%S)"
    mv "$TARGET_SKILL_DIR" "$BACKUP_DIR"
    echo "✅ 已备份到: $BACKUP_DIR"
fi

# 复制文件
cp -r "$SKILL_DIR" "$TARGET_SKILL_DIR"

# 移除不需要的文件
rm -f "$TARGET_SKILL_DIR/install_for_claude_code.sh" 2>/dev/null || true

# 设置执行权限
chmod +x "$TARGET_SKILL_DIR/coding_skill.py"
chmod +x "$TARGET_SKILL_DIR/env_check.py"
chmod +x "$TARGET_SKILL_DIR/git_tools.py"
chmod +x "$TARGET_SKILL_DIR/plan_manager.py"

echo "✅ 技能复制完成"

# 创建环境变量配置
ENV_FILE="$HOME/.coding_skill_env"
cat > "$ENV_FILE" << EOF
# Coding Skill 环境配置
export CODING_SKILL_PATH="$TARGET_SKILL_DIR"
export PYTHONPATH="\$CODING_SKILL_PATH:\$PYTHONPATH"
alias coding-skill="python \$CODING_SKILL_PATH/coding_skill.py"
EOF

echo "📝 环境配置已保存到: $ENV_FILE"
echo ""
echo "📋 使用说明:"
echo "  1. 加载环境配置: source $ENV_FILE"
echo "  2. 直接调用: python $TARGET_SKILL_DIR/coding_skill.py env-check"
echo "  3. 使用别名: coding-skill env-check"
echo ""
echo "🎯 在 Claude Code 中使用:"
echo "  在 Claude Code 对话中，可以通过 Skill 工具调用:"
echo "  Skill coding-skill env-check"
echo "  Skill coding-skill git-tools commit --feature-id F-1.1 --feature-name '功能名'"
echo ""
echo "🔧 验证安装:"
echo "  $TARGET_SKILL_DIR/coding_skill.py --help"
echo ""

# 验证安装
echo "🧪 验证安装..."
"$TARGET_SKILL_DIR/coding_skill.py" --help > /dev/null 2>&1 && echo "✅ 安装验证成功" || echo "⚠️  安装验证可能有警告"

echo ""
echo "========================================="
echo "    Coding Skill Claude Code 安装完成！"
echo "========================================="
echo ""
echo "📚 文档:"
echo "  - 集成指南: $TARGET_SKILL_DIR/CLAUDE_CODE_INTEGRATION.md"
echo "  - 技能定义: $TARGET_SKILL_DIR/skill.json"
echo "  - 完整文档: $TARGET_SKILL_DIR/README.md"
echo ""
echo "🚀 开始使用:"
echo "  1. 阅读集成指南了解详细信息"
echo "  2. 运行示例项目学习流程"
echo "  3. 应用到你的实际项目"
echo ""
echo "Happy Coding with Claude Code! 🎉"