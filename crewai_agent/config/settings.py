"""
项目配置设置
"""
import os
from typing import Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class Settings:
    """应用配置类"""
    
    # API配置
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    DASHSCOPE_API_KEY: str = os.getenv("DASHSCOPE_API_KEY", "")
    ANTHROPIC_API_KEY: Optional[str] = os.getenv("ANTHROPIC_API_KEY")
    GOOGLE_API_KEY: Optional[str] = os.getenv("GOOGLE_API_KEY")
    
    # 模型配置
    DEFAULT_LLM_PROVIDER: str = os.getenv("DEFAULT_LLM_PROVIDER", "openai")
    QWEN_MODEL: str = os.getenv("QWEN_MODEL", "qwen-plus")
    
    # CrewAI配置
    CREWAI_VERBOSE: bool = os.getenv("CREWAI_VERBOSE", "true").lower() == "true"
    CREWAI_DEBUG: bool = os.getenv("CREWAI_DEBUG", "false").lower() == "true"
    
    # 应用配置
    APP_NAME: str = os.getenv("APP_NAME", "CrewAI智能体测试")
    APP_VERSION: str = os.getenv("APP_VERSION", "0.1.0")
    
    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/crewai.log")
    
    @classmethod
    def validate(cls) -> bool:
        """验证必要的配置项"""
        if cls.DEFAULT_LLM_PROVIDER == "openai" and not cls.OPENAI_API_KEY:
            print("警告: 未设置OPENAI_API_KEY，OpenAI功能可能无法正常工作")
            return False
        elif cls.DEFAULT_LLM_PROVIDER == "qwen" and not cls.DASHSCOPE_API_KEY:
            print("警告: 未设置DASHSCOPE_API_KEY，千问模型功能可能无法正常工作")
            return False
        return True


# 全局配置实例
settings = Settings()
