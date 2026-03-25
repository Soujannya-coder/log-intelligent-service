# coding: utf-8

from fastapi.testclient import TestClient


from typing import Any  # noqa: F401
from log_intelligent_service.models.webhook_request import WebhookRequest  # noqa: F401


def test_webhooks_post(client: TestClient):
    """Test case for webhooks_post

    Register webhook endpoint
    """
    webhook_request = {"url":"url","events":["job.completed","job.completed"]}

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/webhooks",
    #    headers=headers,
    #    json=webhook_request,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

