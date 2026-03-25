# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from log_intelligent_service.apis.webhooks_api_base import BaseWebhooksApi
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
from typing import Any
from log_intelligent_service.models.webhook_request import WebhookRequest
from log_intelligent_service.security_api import get_token_bearerAuth

router = APIRouter()

ns_pkg = log_intelligent_service.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/webhooks",
    responses={
        201: {"description": "Webhook registered"},
    },
    tags=["Webhooks"],
    summary="Register webhook endpoint",
    response_model_by_alias=True,
)
async def webhooks_post(
    webhook_request: WebhookRequest = Body(None, description=""),
    token_bearerAuth: TokenModel = Security(
        get_token_bearerAuth
    ),
) -> None:
    if not BaseWebhooksApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseWebhooksApi.subclasses[0]().webhooks_post(webhook_request)
