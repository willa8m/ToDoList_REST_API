from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    database_url: str
    redis_url: str
    cache_ttl_seconds: int
    cors_origins: list[str]


def get_settings() -> Settings:
    return Settings(
        database_url="postgresql+psycopg://postgres:admin@127.0.0.1:5432/postgres",
        redis_url="redis://127.0.0.1:6379/0",
        cache_ttl_seconds=3600,
        cors_origins=["http://localhost:3000"]
    )
