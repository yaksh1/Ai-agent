"""
Configuration management for the Research & Email Multi-Agent System.
"""

from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field, ConfigDict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # LLM Configuration
    llm_provider: str = Field(default="openai", description="LLM provider (e.g., 'openai', 'anthropic')")
    llm_api_key: str = Field(..., description="API key for the selected LLM provider")
    llm_model: str = Field(default="gpt-4o", description="The specific model to use (e.g., 'gpt-4o', 'claude-3-opus-20240229')")
    llm_base_url: Optional[str] = Field(default=None, description="Optional base URL for the LLM API")

    # Google Custom Search Configuration
    google_api_key: str = Field(..., description="API Key for Google Custom Search")
    google_cse_id: str = Field(..., description="Google Custom Search Engine ID (cx)")

    # Gmail API Configuration
    gmail_credentials_path: str = Field(
        default="credentials/credentials.json",
        description="Path to Google Cloud credentials for Gmail API"
    )
    gmail_token_path: str = Field(
        default="credentials/token.json",
        description="Path to store/load Google API token"
    )

    # Application Configuration
    app_env: str = Field(default="development", description="Application environment ('development' or 'production')")
    log_level: str = Field(default="INFO", description="Logging level")
    debug: bool = Field(default=False, description="Enable debug mode")


def load_settings() -> Settings:
    """Load settings with proper error handling and environment loading."""
    try:
        return Settings()
    except Exception as e:
        error_msg = f"Failed to load settings: {e}"
        if "llm_api_key" in str(e).lower():
            error_msg += "\nMake sure to set LLM_API_KEY in your .env file."
        if "google_api_key" in str(e).lower():
            error_msg += "\nMake sure to set GOOGLE_API_KEY and GOOGLE_CSE_ID in your .env file."
        raise ValueError(error_msg) from e

# Global settings instance
settings = load_settings()
