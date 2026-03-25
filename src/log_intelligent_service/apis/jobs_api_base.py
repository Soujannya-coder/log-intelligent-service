# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictStr
from typing import Any
from log_intelligent_service.models.job_response import JobResponse
from log_intelligent_service.security_api import get_token_bearerAuth

class BaseJobsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseJobsApi.subclasses = BaseJobsApi.subclasses + (cls,)
    async def get_job_status(
        self,
        job_id: StrictStr,
    ) -> JobResponse:
        ...
