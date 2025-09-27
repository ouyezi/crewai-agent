#!/usr/bin/env python3
"""
测试LiteLLM自定义配置
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import litellm
from crewai_agent.config.settings import settings


def test_litellm_custom():
    """测试LiteLLM自定义配置"""
    print("🚀 测试LiteLLM自定义配置")
    print("=" * 50)
    
    try:
        # 设置环境变量
        os.environ["DASHSCOPE_API_KEY"] = settings.DASHSCOPE_API_KEY
        
        # 尝试不同的配置方式
        configs_to_test = [
            {
                "name": "标准DashScope配置",
                "model": "dashscope/qwen-turbo",
                "api_key": settings.DASHSCOPE_API_KEY
            },
            {
                "name": "自定义API基础URL",
                "model": "dashscope/qwen-turbo", 
                "api_key": settings.DASHSCOPE_API_KEY,
                "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1/"
            },
            {
                "name": "使用环境变量",
                "model": "dashscope/qwen-turbo"
            }
        ]
        
        for config in configs_to_test:
            print(f"\n测试配置: {config['name']}")
            try:
                kwargs = {
                    "model": config["model"],
                    "messages": [{"role": "user", "content": "你好"}]
                }
                
                if "api_key" in config:
                    kwargs["api_key"] = config["api_key"]
                if "api_base" in config:
                    kwargs["api_base"] = config["api_base"]
                
                response = litellm.completion(**kwargs)
                print(f"✅ {config['name']} 成功")
                print(f"响应: {response.choices[0].message.content[:100]}...")
                return True
                
            except Exception as e:
                print(f"❌ {config['name']} 失败: {e}")
        
        return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def main():
    """主函数"""
    print("开始测试LiteLLM自定义配置...")
    
    success = test_litellm_custom()
    
    if success:
        print("\n🎉 测试成功！LiteLLM配置正常。")
    else:
        print("\n⚠️  测试失败，请检查配置。")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
