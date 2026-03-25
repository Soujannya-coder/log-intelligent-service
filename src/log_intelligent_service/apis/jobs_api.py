# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.jobs_api_base import BaseJobsApi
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
from typing import Any
from log_intelligent_service.models.job_response import JobResponse
from log_intelligent_service.security_api import get_token_bearerAuth
from log_intelligent_service.services.rca_service import get_job_service
router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/jobs/{job_id}",
    responses={
        200: {"model": JobResponse, "description": "Job status"},
        404: {"description": "Resource not found"},
    },
    tags=["Jobs"],
    summary="Get job status/result",
    response_model_by_alias=True,
)
async def get_job_status(
    job_id: StrictStr = Path(..., description=""),
    token_bearerAuth: TokenModel = Security(
        get_token_bearerAuth
    ),
) -> JobResponse:
    job = get_job_service(job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return JobResponse.from_dict({
        "job_id": job_id,
        "status": job["status"],
        "result": job["result"],
        "error": job["error"]
    })