# CrewAI智能体测试项目

这是一个用于测试和验证CrewAI智能体开发的项目，使用Poetry进行Python包管理。

## 项目概述

本项目旨在探索和验证CrewAI框架的功能，包括：
- 智能体（Agents）的创建和配置
- 任务（Tasks）的定义和执行
- 工具（Tools）的集成和使用
- 团队协作流程的设计
- **多模型支持**：支持OpenAI GPT和阿里云千问模型
- **混合模型协作**：不同智能体可以使用不同的LLM模型
- **最新技术栈**：使用Python 3.11和最新版本的LangChain

## 项目结构

```
crewai-agent/
├── crewai_agent/           # 主要代码包
│   ├── agents/            # 智能体定义
│   │   ├── researcher.py  # 研究员智能体
│   │   └── writer.py      # 写作智能体
│   ├── tasks/             # 任务定义
│   │   ├── research_task.py
│   │   └── writing_task.py
│   ├── tools/             # 工具定义
│   │   └── web_search.py
│   ├── examples/          # 示例代码
│   │   ├── basic_crew.py  # 基础示例
│   │   └── qwen_crew.py   # 千问模型示例
│   └── config/            # 配置管理
│       ├── settings.py    # 配置设置
│       └── llm_factory.py # LLM工厂
├── tests/                 # 测试代码
├── docs/                  # 文档
├── startup.py             # 启动脚本
├── pyproject.toml         # Poetry配置
├── env.example           # 环境变量示例
└── README.md             # 项目说明
```

## 快速开始

### 1. 环境准备

确保已安装Python 3.11+和Poetry：

```bash
# 检查Python版本
python3 --version  # 应该显示3.11或更高版本

# 安装Poetry（如果未安装）
curl -sSL https://install.python-poetry.org | python3 -
```

### 2. 安装依赖

```bash
# 安装项目依赖
poetry install

# 激活虚拟环境
poetry shell
```

### 3. 验证安装

```bash
# 运行版本兼容性测试
poetry run python final_test.py

# 运行千问模型测试（需要配置API密钥）
poetry run python test_qwen.py
```

### 4. 配置环境变量

复制环境变量示例文件并配置：

```bash
cp env.example .env
```

编辑`.env`文件，设置必要的API密钥：

```env
# OpenAI配置（可选）
OPENAI_API_KEY=your_openai_api_key_here

# 千问模型配置（可选）
DASHSCOPE_API_KEY=your_dashscope_api_key_here

# 选择默认LLM提供商
DEFAULT_LLM_PROVIDER=qwen  # 可选: openai, qwen
```

### 5. 运行示例

```bash
# 使用Poetry运行启动脚本
poetry run python startup.py

# 或者激活虚拟环境后直接运行
poetry shell
python startup.py
```

## 功能特性

### 多模型支持

- **OpenAI GPT模型**：支持GPT-4、GPT-3.5等模型
- **阿里云千问模型**：支持qwen-plus、qwen-max、qwen-turbo等模型
- **混合模型协作**：不同智能体可以使用不同的LLM模型

### 智能体类型

1. **研究员智能体** (`researcher.py`)
   - 专门负责信息收集和分析
   - 擅长深入研究和数据挖掘
   - 支持多种LLM模型

2. **写作智能体** (`writer.py`)
   - 负责内容创作和文档编写
   - 将研究结果转化为可读内容
   - 支持多种LLM模型

### 任务类型

1. **研究任务** (`research_task.py`)
   - 定义研究目标和输出要求
   - 配置研究流程和标准

2. **写作任务** (`writing_task.py`)
   - 定义写作要求和格式
   - 确保内容质量和结构

### 工具集成

- **网络搜索工具** (`web_search.py`)
  - 支持实时信息搜索
  - 可扩展自定义搜索逻辑

## 开发指南

### 添加新的智能体

1. 在`crewai_agent/agents/`目录下创建新的智能体文件
2. 继承或使用CrewAI的Agent类
3. 配置智能体的角色、目标和背景故事

### 创建新任务

1. 在`crewai_agent/tasks/`目录下定义任务
2. 使用CrewAI的Task类
3. 指定任务描述、期望输出和负责智能体

### 集成新工具

1. 在`crewai_agent/tools/`目录下创建工具
2. 继承CrewAI的BaseTool类
3. 实现`_run`方法定义工具行为

## 配置说明

### 环境变量

- `OPENAI_API_KEY`: OpenAI API密钥（使用OpenAI模型时必需）
- `DASHSCOPE_API_KEY`: 阿里云DashScope API密钥（使用千问模型时必需）
- `DEFAULT_LLM_PROVIDER`: 默认LLM提供商（openai或qwen）
- `QWEN_MODEL`: 千问模型选择（qwen-plus、qwen-max、qwen-turbo）
- `CREWAI_VERBOSE`: 是否启用详细输出（默认：true）
- `CREWAI_DEBUG`: 是否启用调试模式（默认：false）

### 模型配置

项目支持多种模型配置，通过LLM工厂类统一管理：

```python
# 使用OpenAI模型
llm = LLMFactory.create_llm(provider="openai", model="gpt-4o-mini")

# 使用千问模型
llm = LLMFactory.create_llm(provider="qwen", model="qwen-plus")

# 使用默认配置
llm = LLMFactory.create_llm()
```

### 千问模型使用示例

```python
# 运行千问模型示例
from crewai_agent.examples.qwen_crew import run_qwen_crew
result = run_qwen_crew("人工智能发展趋势")

# 运行混合模型示例
from crewai_agent.examples.qwen_crew import run_mixed_crew
result = run_mixed_crew("区块链技术应用")
```

## 测试

```bash
# 运行测试
poetry run pytest

# 运行特定测试
poetry run pytest tests/test_agents.py
```

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证

本项目采用MIT许可证。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 邮箱：your.email@example.com
- 项目地址：[GitHub链接]

---

**注意**: 使用前请确保已正确配置API密钥，并遵守相关服务的使用条款。
