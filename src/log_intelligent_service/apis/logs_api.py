# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.logs_api_base import BaseLogsApi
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
from pydantic import Field, StrictInt, StrictStr
from typing import Optional
from typing_extensions import Annotated
from log_intelligent_service.models.log_query_result import LogQueryResult
from log_intelligent_service.security_api import get_token_bearerAuth

router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/logs/search",
    responses={
        200: {"model": LogQueryResult, "description": "Logs fetched"},
    },
    tags=["Logs"],
    summary="Natural Language Log Search",
    response_model_by_alias=True,
)
async def logs_search_get(
    query: StrictStr = Query(None, description="", alias="query"),
    page: Optional[StrictInt] = Query(1, description="", alias="page"),
    page_size: Optional[Annotated[int, Field(le=500, strict=True)]] = Query(50, description="", alias="page_size", le=500),
    token_bearerAuth: TokenModel = Security(
        get_token_bearerAuth
    ),
) -> LogQueryResult:
    if not BaseLogsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseLogsApi.subclasses[0]().logs_search_get(query, page, page_size)
