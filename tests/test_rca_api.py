# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import StrictStr  # noqa: F401
from typing import Any, Optional  # noqa: F401
from log_intelligent_service.models.analysis_request import AnalysisRequest  # noqa: F401
from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response  # noqa: F401


def test_create_rca_job(client: TestClient):
    """Test case for create_rca_job

    Start async RCA job
    """
    analysis_request = {"time_range":{"start":"2000-01-23T04:56:07.000+00:00","end":"2000-01-23T04:56:07.000+00:00"},"alert_id":"alert_id"}

    headers = {
        "x_trace_id": 'x_trace_id_example',
        "x_org_id": 'x_org_id_example',
        "x_project_id": 'x_project_id_example',
        "idempotency_key": 'idempotency_key_example',
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/analyze/root-cause",
    #    headers=headers,
    #    json=analysis_request,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

