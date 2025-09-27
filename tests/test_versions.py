#!/usr/bin/env python3
"""
版本兼容性测试脚本
"""
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """检查Python版本"""
    print("=== Python版本检查 ===")
    version = sys.version_info
    print(f"当前Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 11:
        print("✅ Python版本符合要求 (>=3.11)")
        return True
    else:
        print("❌ Python版本不符合要求，需要Python 3.11+")
        return False

def check_installed_packages():
    """检查已安装的包版本"""
    print("\n=== 包版本检查 ===")
    
    packages = [
        "langchain",
        "langchain-core", 
        "langchain-openai",
        "langchain-community",
        "crewai",
        "dashscope",
        "pydantic"
    ]
    
    for package in packages:
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "show", package],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                version_line = [line for line in lines if line.startswith('Version:')]
                if version_line:
                    version = version_line[0].split(':')[1].strip()
                    print(f"✅ {package}: {version}")
                else:
                    print(f"⚠️  {package}: 已安装但无法获取版本")
            else:
                print(f"❌ {package}: 未安装")
        except Exception as e:
            print(f"❌ {package}: 检查失败 - {e}")

def test_imports():
    """测试关键模块导入"""
    print("\n=== 模块导入测试 ===")
    
    test_imports = [
        ("langchain", "LangChain核心模块"),
        ("langchain_core", "LangChain核心组件"),
        ("langchain_openai", "OpenAI集成"),
        ("langchain_community", "社区集成"),
        ("crewai", "CrewAI框架"),
        ("dashscope", "千问模型SDK"),
        ("pydantic", "数据验证库")
    ]
    
    for module, description in test_imports:
        try:
            __import__(module)
            print(f"✅ {module}: {description}")
        except ImportError as e:
            print(f"❌ {module}: {description} - {e}")
        except Exception as e:
            print(f"⚠️  {module}: {description} - {e}")

def test_crewai_functionality():
    """测试CrewAI功能"""
    print("\n=== CrewAI功能测试 ===")
    
    try:
        from crewai import Agent, Task, Crew
        print("✅ CrewAI基础组件导入成功")
        
        # 测试Agent创建
        agent = Agent(
            role="测试智能体",
            goal="测试功能",
            backstory="用于测试的智能体",
            verbose=False
        )
        print("✅ Agent创建成功")
        
        # 测试Task创建
        task = Task(
            description="测试任务",
            expected_output="测试输出",
            agent=agent
        )
        print("✅ Task创建成功")
        
        print("✅ CrewAI基础功能正常")
        return True
        
    except Exception as e:
        print(f"❌ CrewAI功能测试失败: {e}")
        return False

def test_langchain_functionality():
    """测试LangChain功能"""
    print("\n=== LangChain功能测试 ===")
    
    try:
        from langchain_openai import ChatOpenAI
        print("✅ LangChain OpenAI集成正常")
        
        from langchain_core.language_models.llms import LLM
        print("✅ LangChain核心LLM组件正常")
        
        return True
        
    except Exception as e:
        print(f"❌ LangChain功能测试失败: {e}")
        return False

def main():
    """主函数"""
    print("🚀 CrewAI项目版本兼容性测试")
    print("=" * 50)
    
    # 检查Python版本
    python_ok = check_python_version()
    
    # 检查包版本
    check_installed_packages()
    
    # 测试模块导入
    test_imports()
    
    # 测试功能
    crewai_ok = test_crewai_functionality()
    langchain_ok = test_langchain_functionality()
    
    # 总结
    print("\n" + "=" * 50)
    print("📊 测试总结")
    print("=" * 50)
    
    if python_ok and crewai_ok and langchain_ok:
        print("🎉 所有测试通过！项目配置正确。")
        return True
    else:
        print("⚠️  部分测试失败，请检查依赖安装。")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
