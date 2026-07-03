# FastAPI 工业级项目的标准全局配置中心
# BaseSettings，三个功能：1.自动读取 2.自动校验 3.自动类型转换
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET:str
    JWT_ALGORITHM: str
    model_config = SettingsConfigDict(
        env_file=".env",
        # extra="ignore"自动忽略所有多出来的未定义变量,
        # 不会因为.env 里多了无关的其他配置，
        # 导致项目启动失败，是最通用、最灵活的配置
        extra="ignore"
    )


Config = Settings()
