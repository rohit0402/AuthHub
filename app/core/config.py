from pydantic_settings import BaseSettings,SettingsConfigDict


#settings is a python object that reads .env once and keep it available for everywhere
#.env -> settings() ->python code
class Settings(BaseSettings):
    BASE_URL:str
    
    DATABASE_URL:str
    # secret key for jwt token
    SECRET_KEY: str
    # algorithm used for hashing password and jwt token
    ALGORITHM: str
    # access token expire time in minutes
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    VERIFICATION_TOKEN_EXPIRE_MINUTES:int

    RESET_PASSWORD_TOKEN_EXPIRE_MINUTES:int

    SMTP_HOST:str
    SMTP_PORT:int
    SMTP_EMAIL:str
    SMTP_PASSWORD:str

    MAX_LOGIN_ATTEMPTS:int
    BLOCK_TIME:int

    model_config=SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
    
    REFRESH_TOKEN_EXPIRE_DAYS:int
settings = Settings()