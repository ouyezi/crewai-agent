#!/usr/bin/env python3
"""
测试CrewAI与千问模型的集成
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from crewai import Agent, Task, Crew
from crewai_agent.config.llm_factory import LLMFactory
from crewai_agent.config.settings import settings


def test_simple_crewai_qwen():
    """测试简单的CrewAI千问模型集成"""
    print("🚀 测试CrewAI与千问模型集成")
    print("=" * 50)
    
    try:
        # 创建千问模型LLM
        print("1. 创建千问模型LLM...")
        llm = LLMFactory.create_llm(provider="qwen")
        print("✅ 千问模型LLM创建成功")
        
        # 创建简单的智能体
        print("\n2. 创建智能体...")
        agent = Agent(
            role="助手",
            goal="回答用户问题",
            backstory="你是一个友好的AI助手，擅长回答问题",
            verbose=True,
            llm=llm
        )
        print("✅ 智能体创建成功")
        
        # 创建简单任务
        print("\n3. 创建任务...")
        task = Task(
            description="请简单介绍一下人工智能的发展历程",
            expected_output="一段关于人工智能发展历程的简要介绍",
            agent=agent
        )
        print("✅ 任务创建成功")
        
        # 创建团队并执行
        print("\n4. 执行任务...")
        crew = Crew(
            agents=[agent],
            tasks=[task],
            verbose=True
        )
        
        result = crew.kickoff()
        print("\n✅ 任务执行成功！")
        print("\n📝 执行结果:")
        print("-" * 30)
        print(str(result))
        
        return True
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主函数"""
    print("开始测试CrewAI与千问模型集成...")
    
    # 显示配置信息
    print(f"默认LLM提供商: {settings.DEFAULT_LLM_PROVIDER}")
    print(f"千问模型: {settings.QWEN_MODEL}")
    print(f"API密钥状态: {'已设置' if settings.DASHSCOPE_API_KEY else '未设置'}")
    
    success = test_simple_crewai_qwen()
    
    if success:
        print("\n🎉 测试成功！千问模型与CrewAI集成正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
