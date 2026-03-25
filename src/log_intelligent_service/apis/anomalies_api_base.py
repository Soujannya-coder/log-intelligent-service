# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response


class BaseAnomaliesApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseAnomaliesApi.subclasses = BaseAnomaliesApi.subclasses + (cls,)
    async def anomalies_detect_post(
        self,
    ) -> CreateRcaJob202Response:
        ...
