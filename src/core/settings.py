"""Configuration loading for ai_app.

Priority order is: environment variables > YAML file values > model defaults.
"""

from __future__ import annotations

from typing import Any, List, Callable
from pydantic import BaseModel, Field

import os 
import yaml
from pathlib import Path

# LLM settings 模型配置类
class LLMSettins(BaseModel):
    provider: str = Field(..., description="LLM provider name, e.g., 'dashscope', 'openai', etc.")
    model: str = Field(..., description="LLM model name, e.g., 'qwen-max', 'gpt-4', etc.")
    api_key: str = Field(..., description="API key for the LLM provider.")
    base_url: str = Field(..., description="Base URL for the LLM API endpoint.")
    temperature: float = Field(0.7, description="Sampling temperature for the LLM.")
    max_tokens: int = Field(2048, description="Maximum number of tokens to generate.")
    top_p: float = Field(0.9, description="Top-p sampling parameter for the LLM.")

# Embedding settings 向量配置类
# 待补充

class Settings(BaseModel):
    """main settings class for ai_app."""

    llm: LLMSettins
    # embedding: EmbeddingSettings  # 待补充

# 定义配置文件路径
_DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "settings.yaml"
# print(f"Loading configuration from {_DEFAULT_CONFIG_PATH}")

# 从环境变量加载配置
_ENV_OVERRIDES: tuple[tuple[str, tuple[str, ...], Callable[[str], Any]], ...] = (
	("RAG_APP_NAME", ("app_name",), str),
	("RAG_ENVIRONMENT", ("environment",), str),
	("RAG_LLM_PROVIDER", ("llm", "provider"), str),
	("RAG_LLM_MODEL", ("llm", "model"), str),
	("RAG_LLM_API_KEY", ("llm", "api_key"), str),
	("RAG_LLM_TIMEOUT_SECONDS", ("llm", "timeout_seconds"), int),
	("RAG_RETRIEVAL_TOP_K", ("retrieval", "top_k"), int),
)

# 从 YAML 文件加载配置
def _read_yaml(config_path: Path) -> dict[str, Any]:
    # 假如文件不存在，抛出异常
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found at {config_path}")
    
    # 读取 YAML 文件内容
    with open(config_path, "r") as f:
        config_data = yaml.safe_load(f)
    
    # 检查文件格式
    if config_data is None:
        return {}
    
    if not isinstance(config_data, dict):
        raise ValueError(f"Configuration file {config_path} is not a valid YAML mapping.")
    
    return dict(config_data)