from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_file": ".env", "case_sensitive": False}

    app_secret_key: str
    debug: bool = True
    log_level: str = "INFO"
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "deepseek-coder:6.7b"
    ollama_timeout: int = 90
    database_url: str
    confidence_auto_threshold: str = "HIGH"
    max_rollback_checkpoints: int = 5
    ssh_command_timeout: int = 60
    checkpoint_dir: str = "./checkpoints"


settings = Settings()
