# coding: utf-8

from fastapi.testclient import TestClient


from typing import Any, Dict  # noqa: F401


def test_health_baseline_get(client: TestClient):
    """Test case for health_baseline_get

    Get system baseline
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/health/baseline",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

