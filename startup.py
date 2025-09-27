"""
项目启动脚本
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from crewai_agent.examples.basic_crew import run_basic_crew
from crewai_agent.examples.qwen_crew import run_qwen_crew
from crewai_agent.config.settings import settings
from crewai_agent.config.llm_factory import LLMFactory


def main():
    """主函数"""
    print("=" * 50)
    print("CrewAI智能体测试项目启动")
    print("=" * 50)
    
    # 显示配置信息
    print(f"应用名称: {settings.APP_NAME}")
    print(f"应用版本: {settings.APP_VERSION}")
    print(f"默认LLM提供商: {settings.DEFAULT_LLM_PROVIDER}")
    print(f"千问模型: {settings.QWEN_MODEL}")
    print(f"详细模式: {settings.CREWAI_VERBOSE}")
    print(f"调试模式: {settings.CREWAI_DEBUG}")
    
    # 显示可用的LLM提供商
    available_providers = LLMFactory.get_available_providers()
    print(f"可用的LLM提供商: {', '.join(available_providers)}")
    
    # 验证配置
    if not settings.validate():
        print("\n❌ 配置验证失败！")
        print("请确保设置了必要的环境变量")
        if settings.DEFAULT_LLM_PROVIDER == "openai":
            print("- 设置OPENAI_API_KEY")
        elif settings.DEFAULT_LLM_PROVIDER == "qwen":
            print("- 设置DASHSCOPE_API_KEY")
        print("参考env.example文件进行配置")
        return
    
    print("\n✅ 配置验证通过！")
    
    # 运行示例
    print("\n开始运行CrewAI智能体示例...")
    print("-" * 30)
    
    try:
        # 使用千问模型运行示例
        print("使用千问模型运行示例...")
        result = run_qwen_crew("CrewAI智能体开发最佳实践")
        
        print("\n=== 执行结果 ===")
        print(result)
        print("\n✅ 示例执行完成！")
        
    except Exception as e:
        print(f"\n❌ 执行失败: {str(e)}")
        print("请检查依赖安装和配置设置")


if __name__ == "__main__":
    main()
