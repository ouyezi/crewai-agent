#!/usr/bin/env python3
"""
调试CrewAI与千问模型的集成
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


def test_crewai_debug():
    """调试CrewAI与千问模型的集成"""
    print("🚀 调试CrewAI与千问模型集成")
    print("=" * 50)
    
    try:
        # 创建千问模型LLM
        print("1. 创建千问模型LLM...")
        llm = LLMFactory.create_llm(provider="qwen")
        print(f"✅ 千问模型LLM创建成功: {type(llm)}")
        
        # 测试LLM直接调用
        print("\n2. 测试LLM直接调用...")
        response = llm._call("你好")
        print(f"✅ LLM直接调用成功: {response[:50]}...")
        
        # 创建智能体
        print("\n3. 创建智能体...")
        agent = Agent(
            role="助手",
            goal="回答问题",
            backstory="你是一个友好的AI助手",
            verbose=True,
            llm=llm
        )
        print("✅ 智能体创建成功")
        
        # 检查智能体的LLM
        print(f"\n4. 检查智能体的LLM...")
        print(f"智能体LLM类型: {type(agent.llm)}")
        print(f"智能体LLM模型: {getattr(agent.llm, 'model_name', 'No model_name')}")
        
        # 创建简单任务
        print("\n5. 创建任务...")
        task = Task(
            description="请说'你好'",
            expected_output="简单的问候",
            agent=agent
        )
        print("✅ 任务创建成功")
        
        # 创建团队
        print("\n6. 创建团队...")
        crew = Crew(
            agents=[agent],
            tasks=[task],
            verbose=True
        )
        print("✅ 团队创建成功")
        
        # 执行任务
        print("\n7. 执行任务...")
        result = crew.kickoff()
        print("✅ 任务执行成功！")
        print(f"结果: {str(result)[:200]}...")
        
        return True
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主函数"""
    print("开始调试CrewAI与千问模型集成...")
    
    # 显示配置信息
    print(f"默认LLM提供商: {settings.DEFAULT_LLM_PROVIDER}")
    print(f"千问模型: {settings.QWEN_MODEL}")
    print(f"API密钥状态: {'已设置' if settings.DASHSCOPE_API_KEY else '未设置'}")
    
    success = test_crewai_debug()
    
    if success:
        print("\n🎉 测试成功！CrewAI与千问模型集成正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
