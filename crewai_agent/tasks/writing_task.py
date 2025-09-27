"""
写作任务定义
"""
from crewai import Task
from crewai_agent.agents.writer import create_writer_agent


def create_writing_task(content_type: str = "文章") -> Task:
    """创建写作任务"""
    
    writer = create_writer_agent()
    
    return Task(
        description=f"""
        基于研究结果，创作一篇{content_type}。
        
        写作要求：
        1. 结构清晰，逻辑性强
        2. 语言流畅，易于理解
        3. 包含引人入胜的开头和有力的结尾
        4. 适当使用数据和案例支撑观点
        5. 确保内容的准确性和原创性
        """,
        expected_output=f"一篇完整的{content_type}，包含标题、正文和结论",
        agent=writer
    )
