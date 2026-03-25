# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.rca_api_base import BaseRCAApi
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
from typing import Any, Optional
from log_intelligent_service.models.analysis_request import AnalysisRequest
from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response
from log_intelligent_service.security_api import get_token_bearerAuth
from log_intelligent_service.services.rca_service import create_rca_job_service

router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/analyze/root-cause",
    responses={
        202: {"model": CreateRcaJob202Response, "description": "Job accepted"},
        400: {"description": "Invalid input"},
        409: {"description": "Duplicate request (idempotency)"},
    },
    tags=["RCA"],
    summary="Start async RCA job",
    response_model_by_alias=True,
)
async def create_rca_job(
    x_org_id: StrictStr = Header(None, description=""),
    x_project_id: StrictStr = Header(None, description=""),
    analysis_request: AnalysisRequest = Body(None, description=""),
    x_trace_id: Optional[StrictStr] = Header(None, description=""),
    idempotency_key: Optional[StrictStr] = Header(None, description=""),
    token_bearerAuth: TokenModel = Security(
        get_token_bearerAuth
    ),
) -> CreateRcaJob202Response:
    try:
        job_id = await create_rca_job_service(analysis_request.to_dict())

        return {
            "job_id": job_id,
            "status": "pending"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))