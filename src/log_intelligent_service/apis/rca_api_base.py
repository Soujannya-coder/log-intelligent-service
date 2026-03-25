# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictStr
from typing import Any, Optional
from log_intelligent_service.models.analysis_request import AnalysisRequest
from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response
from log_intelligent_service.security_api import get_token_bearerAuth

class BaseRCAApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseRCAApi.subclasses = BaseRCAApi.subclasses + (cls,)
    async def create_rca_job(
        self,
        x_org_id: StrictStr,
        x_project_id: StrictStr,
        analysis_request: AnalysisRequest,
        x_trace_id: Optional[StrictStr],
        idempotency_key: Optional[StrictStr],
    ) -> CreateRcaJob202Response:
        ...
