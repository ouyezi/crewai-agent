#!/usr/bin/env python3
"""
简单的千问模型测试
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from crewai_agent.config.llm_factory import LLMFactory


def test_simple_qwen():
    """简单的千问模型测试"""
    print("🚀 简单千问模型测试")
    print("=" * 50)
    
    try:
        # 创建千问模型LLM
        print("1. 创建千问模型LLM...")
        llm = LLMFactory.create_llm(provider="qwen")
        print("✅ 千问模型LLM创建成功")
        
        # 直接测试LLM调用
        print("\n2. 测试LLM直接调用...")
        response = llm._call("你好，请简单介绍一下自己")
        print("✅ LLM调用成功")
        print(f"响应: {response[:200]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主函数"""
    print("开始简单千问模型测试...")
    
    success = test_simple_qwen()
    
    if success:
        print("\n🎉 测试成功！千问模型工作正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
