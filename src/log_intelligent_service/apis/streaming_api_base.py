# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictStr


class BaseStreamingApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseStreamingApi.subclasses = BaseStreamingApi.subclasses + (cls,)
    async def stream_rca_job_id_get(
        self,
        job_id: StrictStr,
    ) -> str:
        ...
