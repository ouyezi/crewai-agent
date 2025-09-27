#!/usr/bin/env python3
"""
调试LiteLLM与千问模型的集成
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import litellm
from crewai_agent.config.settings import settings


def test_litellm_debug():
    """调试LiteLLM与千问模型的集成"""
    print("🚀 调试LiteLLM与千问模型集成")
    print("=" * 50)
    
    try:
        # 启用调试模式
        litellm._turn_on_debug()
        
        # 设置环境变量
        os.environ["DASHSCOPE_API_KEY"] = settings.DASHSCOPE_API_KEY
        
        print(f"API密钥: {settings.DASHSCOPE_API_KEY[:10]}...")
        print(f"环境变量DASHSCOPE_API_KEY: {os.environ.get('DASHSCOPE_API_KEY', 'Not set')[:10]}...")
        
        # 测试模型
        model = "dashscope/qwen-turbo"
        print(f"\n测试模型: {model}")
        
        try:
            response = litellm.completion(
                model=model,
                messages=[{"role": "user", "content": "你好"}],
                api_key=settings.DASHSCOPE_API_KEY
            )
            print(f"✅ 测试成功")
            print(f"响应: {response.choices[0].message.content[:100]}...")
            return True
            
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            print(f"错误类型: {type(e).__name__}")
            
            # 尝试不同的API密钥设置方式
            print("\n尝试不同的API密钥设置方式...")
            
            # 方法1: 直接在调用中传递
            try:
                response = litellm.completion(
                    model=model,
                    messages=[{"role": "user", "content": "你好"}],
                    api_key=settings.DASHSCOPE_API_KEY
                )
                print("✅ 方法1成功")
                return True
            except Exception as e1:
                print(f"❌ 方法1失败: {e1}")
            
            # 方法2: 使用环境变量
            try:
                response = litellm.completion(
                    model=model,
                    messages=[{"role": "user", "content": "你好"}]
                )
                print("✅ 方法2成功")
                return True
            except Exception as e2:
                print(f"❌ 方法2失败: {e2}")
            
            return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def main():
    """主函数"""
    print("开始调试LiteLLM与千问模型集成...")
    
    success = test_litellm_debug()
    
    if success:
        print("\n🎉 测试成功！LiteLLM与千问模型集成正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
