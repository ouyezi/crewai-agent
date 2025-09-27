"""
网络搜索工具
"""
from crewai_tools import SerperDevTool
from crewai_agent.config.settings import settings


def get_web_search_tool():
    """获取网络搜索工具"""
    # 注意：需要设置SERPER_API_KEY环境变量
    return SerperDevTool()


def get_custom_search_tool():
    """获取自定义搜索工具（示例）"""
    from crewai_tools import BaseTool
    
    class CustomSearchTool(BaseTool):
        name: str = "自定义搜索工具"
        description: str = "用于搜索特定信息的自定义工具"
        
        def _run(self, query: str) -> str:
            """执行搜索"""
            # 这里可以实现自定义的搜索逻辑
            return f"搜索结果：{query}"
    
    return CustomSearchTool()
