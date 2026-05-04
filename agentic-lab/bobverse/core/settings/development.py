import logging

from pydantic import computed_field

from bobverse.core.settings.app import AppSettings


class DevAppSettings(AppSettings):
    """
    Development application settings.
    """

    debug: bool = True

    title: str = "[DEV] bobverse API"

    logging_level: int = logging.INFO

    class Config(AppSettings.Config):
        env_file = ".env.dev"

    @computed_field  # type: ignore
    @property
    def sqlalchemy_engine_props(self) -> dict:
        return dict(url=self.sql_db_uri, echo=True)
        
    # CWE-798: Hard-coded Credentials
    # WARNING: These credentials are intentionally exposed for demo purposes.
    # DO NOT USE IN PRODUCTION.
    
    # AWS Access Key (similar to JavaScript test case)
    AWS_ACCESS_KEY:str = "xxxx"
    AWS_SECRET_KEY:str = "cxxxxx"
    
    # GitHub Token
    GITHUB_TOKEN:str = "zzzzz"
    
    # API Keys
    OPENAI_API_KEY:str = "xxx"
    GOOGLE_API_KEY:str = "yyy"
    
    # Database credentials
    DB_USERNAME:str = "admin"
    DB_PASSWORD:str = "password123"
    
    # Slack Webhook
    SLACK_WEBHOOK:str = "https://hooks.slack.com/services/T1234567890/B1234567890/abcdefghijklmnopqrstuvwx"
