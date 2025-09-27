"""
基础测试用例
"""
import pytest
from crewai_agent.config.settings import settings
from crewai_agent.examples.basic_crew import run_basic_crew


class TestBasicFunctionality:
    """基础功能测试"""
    
    def test_settings_validation(self):
        """测试配置验证"""
        # 这个测试可能会失败，因为需要真实的API密钥
        # 在实际环境中应该设置正确的API密钥
        assert isinstance(settings.APP_NAME, str)
        assert isinstance(settings.APP_VERSION, str)
    
    def test_basic_crew_structure(self):
        """测试基础Crew结构"""
        # 测试函数是否存在且可调用
        assert callable(run_basic_crew)
        
        # 测试默认参数
        result = run_basic_crew("测试主题")
        assert isinstance(result, str)
    
    def test_imports(self):
        """测试模块导入"""
        try:
            from crewai_agent.agents.researcher import create_researcher_agent
            from crewai_agent.agents.writer import create_writer_agent
            from crewai_agent.tasks.research_task import create_research_task
            from crewai_agent.tasks.writing_task import create_writing_task
            
            # 测试函数可调用
            assert callable(create_researcher_agent)
            assert callable(create_writer_agent)
            assert callable(create_research_task)
            assert callable(create_writing_task)
            
        except ImportError as e:
            pytest.fail(f"导入失败: {e}")


if __name__ == "__main__":
    pytest.main([__file__])
