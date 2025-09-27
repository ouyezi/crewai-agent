"""
研究员智能体
"""
from crewai import Agent
from crewai_agent.config.llm_factory import LLMFactory
from crewai_agent.config.settings import settings


def create_researcher_agent() -> Agent:
    """创建研究员智能体"""
    
    # 初始化LLM（使用千问模型）
    llm = LLMFactory.create_llm(temperature=0.1)
    
    return Agent(
        role="研究员",
        goal="进行深入的研究和分析，提供准确、详细的信息",
        backstory="""你是一位经验丰富的研究员，擅长从多个角度分析问题，
        能够深入挖掘信息，提供全面而准确的研究结果。你注重事实的准确性，
        善于从复杂的信息中提取关键要点。""",
        verbose=settings.CREWAI_VERBOSE,
        allow_delegation=False,
        llm=llm
    )
