"""
使用千问模型的CrewAI智能体示例
"""
from crewai import Crew, Process
from crewai_agent.agents.researcher import create_researcher_agent
from crewai_agent.agents.writer import create_writer_agent
from crewai_agent.tasks.research_task import create_research_task
from crewai_agent.tasks.writing_task import create_writing_task
from crewai_agent.config.settings import settings


def run_qwen_crew(topic: str = "人工智能的发展趋势") -> str:
    """运行使用千问模型的智能体团队"""
    
    # 验证配置
    if not settings.validate():
        return "配置验证失败，请检查环境变量设置"
    
    try:
        # 创建使用千问模型的智能体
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
    print("=== 千问模型CrewAI智能体示例 ===")
    
    # 运行千问模型示例
    print("\n1. 使用千问模型的研究团队:")
    result1 = run_qwen_crew("量子计算的应用前景")
    print("结果:", result1)
    
    # 运行混合模型示例
    print("\n2. 混合模型团队（研究员用千问，写作用OpenAI）:")
    result2 = run_mixed_crew("区块链技术的发展")
    print("结果:", result2)
