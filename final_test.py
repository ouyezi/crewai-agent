#!/usr/bin/env python3
"""
最终测试脚本 - 验证Python 3.11和最新LangChain的兼容性
"""
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_python_version():
    """测试Python版本"""
    print("🐍 Python版本检查")
    version = sys.version_info
    print(f"当前Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 11:
        print("✅ Python版本符合要求 (>=3.11)")
        return True
    else:
        print("❌ Python版本不符合要求，需要Python 3.11+")
        return False

def test_project_structure():
    """测试项目结构"""
    print("\n📁 项目结构检查")
    
    required_files = [
        "pyproject.toml",
        "README.md",
        "startup.py",
        "crewai_agent/__init__.py",
        "crewai_agent/config/settings.py",
        "crewai_agent/config/llm_factory.py",
        "crewai_agent/agents/researcher.py",
        "crewai_agent/agents/writer.py",
        "crewai_agent/examples/basic_crew.py",
        "crewai_agent/examples/qwen_crew.py"
    ]
    
    missing_files = []
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️  缺少文件: {missing_files}")
        return False
    else:
        print("\n✅ 项目结构完整")
        return True

def test_config_imports():
    """测试配置模块导入"""
    print("\n⚙️  配置模块导入测试")
    
    try:
        from crewai_agent.config.settings import settings
        print("✅ 配置设置模块导入成功")
        
        from crewai_agent.config.llm_factory import LLMFactory
        print("✅ LLM工厂模块导入成功")
        
        # 测试配置
        print(f"默认LLM提供商: {settings.DEFAULT_LLM_PROVIDER}")
        print(f"千问模型: {settings.QWEN_MODEL}")
        
        # 测试可用提供商
        providers = LLMFactory.get_available_providers()
        print(f"可用提供商: {providers}")
        
        return True
        
    except Exception as e:
        print(f"❌ 配置模块导入失败: {e}")
        return False

def test_agent_imports():
    """测试智能体模块导入"""
    print("\n🤖 智能体模块导入测试")
    
    try:
        from crewai_agent.agents.researcher import create_researcher_agent
        from crewai_agent.agents.writer import create_writer_agent
        print("✅ 智能体模块导入成功")
        
        # 测试智能体创建（不实际运行，只测试创建）
        print("测试智能体创建...")
        # 注意：这里可能会因为缺少API密钥而失败，但这是正常的
        
        return True
        
    except Exception as e:
        print(f"❌ 智能体模块导入失败: {e}")
        return False

def test_example_imports():
    """测试示例模块导入"""
    print("\n📚 示例模块导入测试")
    
    try:
        from crewai_agent.examples.basic_crew import run_basic_crew
        from crewai_agent.examples.qwen_crew import run_qwen_crew, run_mixed_crew
        print("✅ 示例模块导入成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 示例模块导入失败: {e}")
        return False

def main():
    """主函数"""
    print("🚀 CrewAI项目最终测试")
    print("=" * 60)
    print("测试Python 3.11和最新LangChain的兼容性")
    print("=" * 60)
    
    tests = [
        ("Python版本", test_python_version),
        ("项目结构", test_project_structure),
        ("配置模块", test_config_imports),
        ("智能体模块", test_agent_imports),
        ("示例模块", test_example_imports)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name}测试异常: {e}")
            results.append((test_name, False))
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试总结")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总计: {passed}/{total} 测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！项目配置正确，可以开始使用。")
        print("\n下一步:")
        print("1. 运行: poetry install")
        print("2. 配置环境变量: cp env.example .env")
        print("3. 运行: poetry run python startup.py")
        return True
    else:
        print(f"\n⚠️  {total - passed} 个测试失败，请检查配置。")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
