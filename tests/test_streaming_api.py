# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import StrictStr  # noqa: F401


def test_stream_rca_job_id_get(client: TestClient):
    """Test case for stream_rca_job_id_get

    Stream RCA progress (SSE)
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/stream/rca/{job_id}".format(job_id='job_id_example'),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

