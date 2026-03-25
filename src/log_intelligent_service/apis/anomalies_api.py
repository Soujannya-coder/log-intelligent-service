# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.anomalies_api_base import BaseAnomaliesApi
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
from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response


router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/anomalies/detect",
    responses={
        202: {"model": CreateRcaJob202Response, "description": "Job accepted"},
    },
    tags=["Anomalies"],
    summary="Start anomaly detection job",
    response_model_by_alias=True,
)
async def anomalies_detect_post(
) -> CreateRcaJob202Response:
    if not BaseAnomaliesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseAnomaliesApi.subclasses[0]().anomalies_detect_post()
