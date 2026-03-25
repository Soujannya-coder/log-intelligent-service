# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field, StrictInt, StrictStr
from typing import Optional
from typing_extensions import Annotated
from log_intelligent_service.models.log_query_result import LogQueryResult
from log_intelligent_service.security_api import get_token_bearerAuth

class BaseLogsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseLogsApi.subclasses = BaseLogsApi.subclasses + (cls,)
    async def logs_search_get(
        self,
        query: StrictStr,
        page: Optional[StrictInt],
        page_size: Optional[Annotated[int, Field(le=500, strict=True)]],
    ) -> LogQueryResult:
        ...
