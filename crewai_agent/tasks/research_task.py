"""
研究任务定义
"""
from crewai import Task
from crewai_agent.agents.researcher import create_researcher_agent


def create_research_task(topic: str) -> Task:
    """创建研究任务"""
    
    researcher = create_researcher_agent()
    
    return Task(
        description=f"""
        请对以下主题进行深入研究：{topic}
        
        研究要求：
        1. 收集相关的背景信息
        2. 分析关键趋势和发展
        3. 识别重要的观点和见解
        4. 提供数据支撑和案例
        5. 总结主要发现
        """,
        expected_output="一份详细的研究报告，包含背景、分析、关键发现和结论",
        agent=researcher
    )
