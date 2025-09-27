#!/bin/bash

# CrewAI智能体项目安装脚本

echo "🚀 开始安装CrewAI智能体项目..."

# 检查Python版本
echo "检查Python版本..."
python_version=$(python3 --version 2>&1 | cut -d' ' -f2 | cut -d'.' -f1,2)
required_version="3.11"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then
    echo "✅ Python版本符合要求: $python_version"
else
    echo "❌ Python版本不符合要求，需要Python 3.11+，当前版本: $python_version"
    echo "请升级Python版本后重试"
    exit 1
fi

# 检查Poetry是否已安装
if ! command -v poetry &> /dev/null; then
    echo "❌ Poetry未安装，正在安装..."
    curl -sSL https://install.python-poetry.org | python3 -
    echo "✅ Poetry安装完成"
else
    echo "✅ Poetry已安装"
fi

# 安装项目依赖
echo "📦 安装项目依赖..."
poetry install

# 创建环境变量文件（如果不存在）
if [ ! -f .env ]; then
    echo "📝 创建环境变量文件..."
    cp env.example .env
    echo "⚠️  请编辑.env文件，设置您的API密钥"
else
    echo "✅ 环境变量文件已存在"
fi

# 创建日志目录
mkdir -p logs

echo ""
echo "🎉 安装完成！"
echo ""
echo "下一步："
echo "1. 编辑.env文件，设置您的API密钥："
echo "   - 使用OpenAI: 设置OPENAI_API_KEY"
echo "   - 使用千问模型: 设置DASHSCOPE_API_KEY"
echo "   - 选择默认提供商: 设置DEFAULT_LLM_PROVIDER"
echo ""
echo "2. 运行版本兼容性测试:"
echo "   poetry run python test_versions.py"
echo ""
echo "3. 运行千问模型测试:"
echo "   poetry run python test_qwen.py"
echo ""
echo "4. 运行主程序:"
echo "   poetry run python startup.py"
echo ""
echo "或者激活虚拟环境后运行："
echo "poetry shell"
echo "python startup.py"
