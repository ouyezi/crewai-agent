"""
基础CrewAI智能体示例
"""
from crewai import Crew, Process
from crewai_agent.agents.researcher import create_researcher_agent
from crewai_agent.agents.writer import create_writer_agent
from crewai_agent.tasks.research_task import create_research_task
from crewai_agent.tasks.writing_task import create_writing_task
from crewai_agent.config.settings import settings


def run_basic_crew(topic: str = "人工智能的发展趋势") -> str:
    """运行基础智能体团队（使用千问模型）"""
    
    # 验证配置
    if not settings.validate():
        return "配置验证失败，请检查环境变量设置"
    
    try:
        # 创建智能体
        researcher = create_researcher_agent()
        writer = create_writer_agent()
        
        # 创建任务
        research_task = create_research_task(topic)
        writing_task = create_writing_task("研究报告")
        
        # 创建团队
        crew = Crew(
            agents=[researcher, writer],
            tasks=[research_task, writing_task],
            process=Process.sequential,
            verbose=settings.CREWAI_VERBOSE
        )
        
        # 执行任务
        result = crew.kickoff()
        
        return str(result)
        
    except Exception as e:
        return f"执行过程中出现错误: {str(e)}"


if __name__ == "__main__":
    # 运行示例
    result = run_basic_crew("量子计算的应用前景")
    print("=== CrewAI智能体执行结果 ===")
    print(result)
