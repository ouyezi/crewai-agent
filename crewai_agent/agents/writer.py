"""
写作智能体
"""
from crewai import Agent
from crewai_agent.config.llm_factory import LLMFactory
from crewai_agent.config.settings import settings


def create_writer_agent() -> Agent:
    """创建写作智能体"""
    
    # 初始化LLM（使用千问模型）
    llm = LLMFactory.create_llm(temperature=0.3)
    
    return Agent(
        role="写作专家",
        goal="将研究结果转化为清晰、有吸引力的内容",
        backstory="""你是一位专业的写作专家，擅长将复杂的信息转化为
        易于理解、引人入胜的内容。你能够根据不同的受众调整写作风格，
        确保内容既准确又具有可读性。""",
        verbose=settings.CREWAI_VERBOSE,
        allow_delegation=False,
        llm=llm
    )
