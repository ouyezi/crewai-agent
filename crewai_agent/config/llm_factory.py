"""
LLM工厂类，用于创建不同的语言模型实例（简化版本）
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
    ):
        """
        根据配置创建LLM实例（仅支持千问模型）
        
        Args:
            provider: LLM提供商（仅支持qwen）
            model: 模型名称
            temperature: 温度参数
            **kwargs: 其他参数
            
        Returns:
            LLM实例
        """
        # 强制使用千问模型
        provider = "qwen"
        model = model or f"dashscope/{settings.QWEN_MODEL}"
        
        return LLMFactory._create_qwen_llm(model, temperature, **kwargs)
    
    
    @staticmethod
    def _create_qwen_llm(model: str, temperature: float, **kwargs):
        """创建千问模型LLM实例"""
        try:
            # 使用LiteLLM直接创建，因为LangChain的Tongyi有问题
            import litellm
            
            # 设置环境变量
            import os
            os.environ["DASHSCOPE_API_KEY"] = settings.DASHSCOPE_API_KEY
            
            # 创建自定义LLM类
            from langchain_core.language_models.llms import LLM
            
            class QwenLiteLLM(LLM):
                """使用LiteLLM的千问模型包装器"""
                
                model_name: str = "dashscope/qwen-turbo"
                temperature: float = 0.1
                api_base: str = "https://dashscope.aliyuncs.com/compatible-mode/v1/"
                api_key: str = ""
                base_url: str = ""
                
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    # 设置API密钥和基础URL
                    self.api_key = settings.DASHSCOPE_API_KEY
                    self.base_url = self.api_base
                
                def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
                    """调用千问模型"""
                    try:
                        response = litellm.completion(
                            model=self.model_name,
                            messages=[{"role": "user", "content": prompt}],
                            temperature=self.temperature,
                            api_base=self.api_base,
                            api_key=settings.DASHSCOPE_API_KEY
                        )
                        return response.choices[0].message.content
                    except Exception as e:
                        return f"调用千问模型时出错: {str(e)}"
                
                @property
                def _llm_type(self) -> str:
                    return "qwen_litellm"
            
            return QwenLiteLLM(
                model_name=model,
                temperature=temperature,
                **kwargs
            )
        except ImportError:
            # 如果langchain_community没有Tongyi，使用dashscope直接调用
            try:
                from dashscope import Generation
                from langchain_core.language_models.llms import LLM
                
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
        """获取可用的LLM提供商列表（仅支持千问模型）"""
        providers = []
        
        try:
            import dashscope  # noqa: F401
            providers.append("qwen")
        except ImportError:
            pass
            
        return providers
