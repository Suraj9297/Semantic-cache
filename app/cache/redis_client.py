import redis
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=False
)


def check_connection():
    try:
        return redis_client.ping()
    except redis.RedisError:
        return False
