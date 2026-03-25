# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.streaming_api_base import BaseStreamingApi
import log_intelligent_service.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from log_intelligent_service.models.extra_models import TokenModel  # noqa: F401
from pydantic import StrictStr


router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/stream/rca/{job_id}",
    responses={
        200: {"model": str, "description": "Event stream"},
    },
    tags=["Streaming"],
    summary="Stream RCA progress (SSE)",
    response_model_by_alias=True,
)
async def stream_rca_job_id_get(
    job_id: StrictStr = Path(..., description=""),
) -> str:
    if not BaseStreamingApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseStreamingApi.subclasses[0]().stream_rca_job_id_get(job_id)
