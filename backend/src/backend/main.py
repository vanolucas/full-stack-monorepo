from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.dependencies import dispose_engine, init_db
from shared_lib.config import get_shared_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
    await dispose_engine()


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, lifespan=lifespan)

    # CORS
    shared = get_shared_settings()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[o.strip() for o in shared.cors_allowed_origins.split(",") if o.strip()],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routes
    from backend.api.v1.routes.hello import router as hello_router

    app.include_router(hello_router)

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
