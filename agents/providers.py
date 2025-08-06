"""
Flexible provider configuration for LLM models.
"""

from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.anthropic import AnthropicProvider
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai.models.google import GoogleModel
from .settings import settings

def get_llm_model():
    """
    Get LLM model configuration based on environment variables.
    Supports multiple providers like OpenAI, Anthropic and Google.
    """
    provider_name = settings.llm_provider.lower()
    
    if provider_name == "openai":
        provider = OpenAIProvider(
            base_url=settings.llm_base_url, 
            api_key=settings.llm_api_key
        )
        return OpenAIModel(settings.llm_model, provider=provider)
    elif provider_name == "anthropic":
        provider = AnthropicProvider(api_key=settings.llm_api_key)
        return AnthropicModel(settings.llm_model, provider=provider)
    elif provider_name in ("google", "gemini"):
        provider = GoogleProvider(api_key=settings.llm_api_key)
        return GoogleModel(settings.llm_model, provider=provider)
    # Add other providers here as needed
    else:
        raise ValueError(f"Unsupported LLM provider: {settings.llm_provider}")

def get_model_info() -> dict:
    """
    Get information about current model configuration.
    """
    return {
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
        "llm_base_url": settings.llm_base_url,
    }
