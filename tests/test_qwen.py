#!/usr/bin/env python3
"""
千问模型测试脚本
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from crewai_agent.config.llm_factory import LLMFactory
from crewai_agent.config.settings import settings


def test_qwen_support():
    """测试千问模型支持"""
    print("=== 千问模型支持测试 ===")
    
    # 检查可用的提供商
    providers = LLMFactory.get_available_providers()
    print(f"可用的LLM提供商: {providers}")
    
    # 检查配置
    print(f"默认LLM提供商: {settings.DEFAULT_LLM_PROVIDER}")
    print(f"千问模型: {settings.QWEN_MODEL}")
    print(f"DashScope API密钥: {'已设置' if settings.DASHSCOPE_API_KEY else '未设置'}")
    
    # 测试千问模型创建
    if "qwen" in providers and settings.DASHSCOPE_API_KEY:
        try:
            print("\n测试千问模型创建...")
            llm = LLMFactory.create_llm(provider="qwen")
            print("✅ 千问模型创建成功")
            
            # 测试简单调用
            print("\n测试千问模型调用...")
            response = llm._call("你好，请简单介绍一下自己")
            print(f"千问模型响应: {response[:100]}...")
            
        except Exception as e:
            print(f"❌ 千问模型测试失败: {e}")
    else:
        print("⚠️  千问模型不可用，请检查配置和依赖")
    
    # 测试OpenAI模型
    if "openai" in providers and settings.OPENAI_API_KEY:
        try:
            print("\n测试OpenAI模型创建...")
            llm = LLMFactory.create_llm(provider="openai")
            print("✅ OpenAI模型创建成功")
        except Exception as e:
            print(f"❌ OpenAI模型测试失败: {e}")
    else:
        print("⚠️  OpenAI模型不可用，请检查配置和依赖")


if __name__ == "__main__":
    test_qwen_support()
