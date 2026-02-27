from collections.abc import AsyncGenerator
from functools import lru_cache

from sqlalchemy.ext.asyncio import AsyncSession

from backend.config import Settings, settings
from shared_lib.config import SharedSettings
from shared_lib.database import create_engine, create_session_factory


def get_settings() -> Settings:
    return settings


@lru_cache
def get_shared_settings() -> SharedSettings:
    return SharedSettings()


_engine = None
_session_factory = None


def init_db() -> None:
    global _engine, _session_factory
    if _engine is None:
        shared = get_shared_settings()
        _engine = create_engine(
            shared.database_url,
            echo=shared.database_echo,
        )
        _session_factory = create_session_factory(_engine)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    if _session_factory is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    async with _session_factory() as session:
        yield session


async def dispose_engine() -> None:
    global _engine, _session_factory
    if _engine is not None:
        await _engine.dispose()
        _engine = None
        _session_factory = None
