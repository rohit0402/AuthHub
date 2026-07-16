from app.core.redis import redis_client
from app.core.config import settings
from app.core.logging_config import logger

def get_key(identifier:str):
    return f"login_attempts:{identifier}"

def is_blocked(identifier:str)->bool:
    key=get_key(identifier)
    attempts=redis_client.get(key)

    if attempts is None:
        return False
    logger.debug("Redis key: %s attempts: %s", key, attempts)
    return int(attempts)>=settings.MAX_LOGIN_ATTEMPTS

def record_failed_attempt(identifier:str):
    key=get_key(identifier)

    attempts=redis_client.incr(key)
    if attempts==1:
        redis_client.expire(key,settings.BLOCK_TIME)

    return attempts

def reset_failed_attempts(identifier:str):
    key=get_key(identifier)
    redis_client.delete(key)

def get_remaining_time(identifier:str)->int:
    key=get_key(identifier)

    ttl=redis_client.ttl(key)
    return max(ttl,0)
    