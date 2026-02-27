"""Hello API routes."""

from __future__ import annotations

import logging

from fastapi import APIRouter

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/hello", tags=["hello"])


@router.get("/hello")
async def hello():
    """Return a hello message."""
    return {"message": "Hello, world!"}
