# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from typing import Any
from log_intelligent_service.models.webhook_request import WebhookRequest
from log_intelligent_service.security_api import get_token_bearerAuth

class BaseWebhooksApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseWebhooksApi.subclasses = BaseWebhooksApi.subclasses + (cls,)
    async def webhooks_post(
        self,
        webhook_request: WebhookRequest,
    ) -> None:
        ...
