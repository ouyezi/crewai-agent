#!/usr/bin/env python3
"""
直接测试千问模型与LiteLLM的集成
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import litellm
from crewai_agent.config.settings import settings


def test_litellm_qwen():
    """直接测试LiteLLM与千问模型的集成"""
    print("🚀 直接测试LiteLLM与千问模型集成")
    print("=" * 50)
    
    try:
        # 设置API密钥
        os.environ["DASHSCOPE_API_KEY"] = settings.DASHSCOPE_API_KEY
        
        # 测试不同的模型名称
        models_to_test = [
            "dashscope/qwen-turbo",
            "dashscope/qwen-plus", 
            "dashscope/qwen-flash"
        ]
        
        for model in models_to_test:
            print(f"\n测试模型: {model}")
            try:
                response = litellm.completion(
                    model=model,
                    messages=[{"role": "user", "content": "你好，请简单介绍一下自己"}],
                    api_key=settings.DASHSCOPE_API_KEY
                )
                print(f"✅ {model} 测试成功")
                print(f"响应: {response.choices[0].message.content[:100]}...")
                return True
            except Exception as e:
                print(f"❌ {model} 测试失败: {e}")
        
        return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def main():
    """主函数"""
    print("开始直接测试LiteLLM与千问模型集成...")
    
    # 显示配置信息
    print(f"API密钥状态: {'已设置' if settings.DASHSCOPE_API_KEY else '未设置'}")
    print(f"API密钥: {settings.DASHSCOPE_API_KEY[:10]}...")
    
    success = test_litellm_qwen()
    
    if success:
        print("\n🎉 测试成功！千问模型与LiteLLM集成正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
