import json
import redis


class RedisCacheBackend:
    """Redis cache backend for storing and retrieving cached data"""

    def __init__(self, redis_url: str, ttl_seconds: int = 3600):
        self.redis = redis.from_url(redis_url, decode_responses=True)
        self.ttl_seconds = ttl_seconds

    def set(self, key: str, value: dict) -> None:
        """Set value in cache with TTL"""
        self.redis.set(key, json.dumps(value), ex=self.ttl_seconds)

    def get(self, key: str) -> dict | None:
        """Get value from cache"""
        value = self.redis.get(key)
        if value is not None:
            return json.loads(value)
        return None

    def delete(self, key: str) -> None:
        """Delete value from cache"""
        self.redis.delete(key)
