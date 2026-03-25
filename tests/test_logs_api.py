# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field, StrictInt, StrictStr  # noqa: F401
from typing import Optional  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from log_intelligent_service.models.log_query_result import LogQueryResult  # noqa: F401


def test_logs_search_get(client: TestClient):
    """Test case for logs_search_get

    Natural Language Log Search
    """
    params = [("query", 'query_example'),     ("page", 1),     ("page_size", 50)]
    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/logs/search",
    #    headers=headers,
    #    params=params,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

