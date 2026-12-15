
import sys
import os
import pytest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from fastapi_app import app


@pytest.fixture
def client():

    with TestClient(app) as test_client:
        yield test_client


def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_predict(client):

    response = client.post(
        "/predict",
        json={"text": "I was charged twice"}
    )

    assert response.status_code == 200

    result = response.json()

    assert "category" in result
    assert "priority" in result
    assert "confidence" in result


def test_empty_text(client):

    response = client.post(
        "/predict",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_missing_text(client):

    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 422
