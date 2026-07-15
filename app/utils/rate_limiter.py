from app.core.redis import redis_client

MAX_ATTEMPTS=3
BLOCK_TIME=600

def get_key(identifier:str):
    return f"login_attempts:{identifier}"

def is_blocked(identifier:str)->bool:
    key=get_key(identifier)
    attempts=redis_client.get(key)

    if attempts is None:
        return False
    
    print(f"Redis key: {key}")
    print(f"attempts: {attempts}")
    return int(attempts)>=MAX_ATTEMPTS

def record_failed_attempt(identifier:str):
    key=get_key(identifier)

    attempts=redis_client.incr(key)
    if attempts==1:
        redis_client.expire(key,BLOCK_TIME)

    return attempts

def reset_failed_attempts(identifier:str):
    key=get_key(identifier)
    redis_client.delete(key)
    