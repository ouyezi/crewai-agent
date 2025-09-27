#!/usr/bin/env python3
"""
直接测试DashScope SDK
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from crewai_agent.config.settings import settings


def test_dashscope_direct():
    """直接测试DashScope SDK"""
    print("🚀 直接测试DashScope SDK")
    print("=" * 50)
    
    try:
        from dashscope import Generation
        
        # 设置API密钥
        os.environ["DASHSCOPE_API_KEY"] = settings.DASHSCOPE_API_KEY
        
        print(f"API密钥: {settings.DASHSCOPE_API_KEY[:10]}...")
        
        # 测试不同的模型
        models_to_test = [
            "qwen-turbo",
            "qwen-plus",
            "qwen-flash"
        ]
        
        for model in models_to_test:
            print(f"\n测试模型: {model}")
            try:
                response = Generation.call(
                    model=model,
                    prompt="你好，请简单介绍一下自己",
                    api_key=settings.DASHSCOPE_API_KEY
                )
                
                if response.status_code == 200:
                    print(f"✅ {model} 测试成功")
                    print(f"响应: {response.output.text[:100]}...")
                    return True
                else:
                    print(f"❌ {model} 测试失败: {response.message}")
                    
            except Exception as e:
                print(f"❌ {model} 测试失败: {e}")
        
        return False
        
    except ImportError as e:
        print(f"❌ 导入DashScope失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def main():
    """主函数"""
    print("开始直接测试DashScope SDK...")
    
    success = test_dashscope_direct()
    
    if success:
        print("\n🎉 测试成功！DashScope SDK工作正常。")
    else:
        print("\n⚠️  测试失败，请检查API密钥和网络连接。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
