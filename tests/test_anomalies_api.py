# coding: utf-8

from fastapi.testclient import TestClient


from log_intelligent_service.models.create_rca_job202_response import CreateRcaJob202Response  # noqa: F401


def test_anomalies_detect_post(client: TestClient):
    """Test case for anomalies_detect_post

    Start anomaly detection job
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/anomalies/detect",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

