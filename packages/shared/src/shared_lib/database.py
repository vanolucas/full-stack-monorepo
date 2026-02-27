"""Async database engine and session factory."""

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine


def create_engine(
    url: str,
    *,
    echo: bool = False,
    pool_size: int = 5,
    max_overflow: int = 10,
):
    """Create an async SQLAlchemy engine.

    The URL must use the ``postgresql+asyncpg://`` scheme.
    """
    return create_async_engine(
        url,
        echo=echo,
        pool_size=pool_size,
        max_overflow=max_overflow,
    )


def create_session_factory(engine) -> async_sessionmaker[AsyncSession]:
    """Create a session factory bound to an existing async engine."""
    return async_sessionmaker(engine, expire_on_commit=False)


async def dispose_engine(engine) -> None:
    """Dispose of an async engine, closing all pooled connections."""
    await engine.dispose()
