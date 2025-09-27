"""
LLM工厂类，用于创建不同的语言模型实例
"""
from typing import Union, Optional, List
from crewai_agent.config.settings import settings


class LLMFactory:
    """LLM工厂类"""
    
    @staticmethod
    def create_llm(
        provider: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = 0.1,
        **kwargs
    ) -> Union[ChatOpenAI, object]:
        """
        根据配置创建LLM实例
        
        Args:
            provider: LLM提供商 (openai, qwen)
            model: 模型名称
            temperature: 温度参数
            **kwargs: 其他参数
            
        Returns:
            LLM实例
        """
        provider = provider or settings.DEFAULT_LLM_PROVIDER
        model = model or (settings.QWEN_MODEL if provider == "qwen" else "gpt-4o-mini")
        
        if provider == "openai":
            return LLMFactory._create_openai_llm(model, temperature, **kwargs)
        elif provider == "qwen":
            return LLMFactory._create_qwen_llm(model, temperature, **kwargs)
        else:
            raise ValueError(f"不支持的LLM提供商: {provider}")
    
    @staticmethod
    def _create_openai_llm(model: str, temperature: float, **kwargs):
        """创建OpenAI LLM实例"""
        try:
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(
                model=model,
                temperature=temperature,
                api_key=settings.OPENAI_API_KEY,
                **kwargs
            )
        except ImportError as exc:
            raise ImportError("请安装langchain-openai: pip install langchain-openai") from exc
    
    @staticmethod
    def _create_qwen_llm(model: str, temperature: float, **kwargs):
        """创建千问模型LLM实例"""
        try:
            from langchain_community.llms import Tongyi
            
            return Tongyi(
                model_name=model,
                temperature=temperature,
                dashscope_api_key=settings.DASHSCOPE_API_KEY,
                **kwargs
            )
        except ImportError:
            # 如果langchain_community没有Tongyi，使用dashscope直接调用
            try:
                from dashscope import Generation
                from langchain_core.language_models.llms import LLM
                # 使用已导入的类型
                
                class QwenLLM(LLM):
                    """千问模型LLM包装器"""
                    
                    model_name: str = "qwen-plus"
                    temperature: float = 0.1
                    dashscope_api_key: str = ""
                    
                    def __init__(self, **kwargs):
                        super().__init__(**kwargs)
                        self.generation = Generation()
                    
                    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
                        """调用千问模型"""
                        try:
                            response = self.generation.call(
                                model=self.model_name,
                                prompt=prompt,
                                temperature=self.temperature,
                                api_key=self.dashscope_api_key
                            )
                            
                            if response.status_code == 200:
                                return response.output.text
                            else:
                                return f"错误: {response.message}"
                        except Exception as e:
                            return f"调用千问模型时出错: {str(e)}"
                    
                    @property
                    def _llm_type(self) -> str:
                        return "qwen"
                
                return QwenLLM(
                    model_name=model,
                    temperature=temperature,
                    dashscope_api_key=settings.DASHSCOPE_API_KEY,
                    **kwargs
                )
                
            except ImportError as exc:
                raise ImportError("请安装dashscope: pip install dashscope") from exc
    
    @staticmethod
    def get_available_providers() -> List[str]:
        """获取可用的LLM提供商列表"""
        providers = ["openai"]
        
        try:
            import dashscope  # noqa: F401
            providers.append("qwen")
        except ImportError:
            pass
            
        return providers
