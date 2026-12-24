
import json
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from main import app

client = TestClient(app)


def create_mock_response(response_text):
    mock_response = MagicMock()

    mock_response.choices[0].message.content = response_text

    mock_response.usage.prompt_tokens = 100
    mock_response.usage.completion_tokens = 50
    mock_response.usage.total_tokens = 150

    return mock_response


def test_successful_analysis():

    mock_result = {
        "candidate_name": "John",
        "score": 85,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": ["AWS"],
        "reasoning": "Good candidate"
    }

    with patch("main.client.chat.completions.create") as mock_llm:

        mock_llm.return_value = create_mock_response(
            json.dumps(mock_result)
        )

        response = client.post(
            "/analyze",
            data={"job_description": "Python Developer"},
            files={
                "resume_file": (
                    "resume.txt",
                    b"John knows Python and SQL",
                    "text/plain"
                )
            }
        )

    assert response.status_code == 200
    assert response.json()["candidate_name"] == "John"


def test_invalid_json_then_success():

    mock_result = {
        "candidate_name": "Priya",
        "score": 90,
        "matched_skills": ["Python"],
        "missing_skills": [],
        "reasoning": "Good skills"
    }

    with patch("main.client.chat.completions.create") as mock_llm, \
         patch("main.asyncio.sleep"):

        mock_llm.side_effect = [
            create_mock_response("Invalid JSON"),
            create_mock_response(json.dumps(mock_result))
        ]

        response = client.post(
            "/analyze",
            data={"job_description": "Python Developer"},
            files={
                "resume_file": (
                    "resume.txt",
                    b"Priya knows Python",
                    "text/plain"
                )
            }
        )

    assert response.status_code == 200
    assert response.json()["candidate_name"] == "Priya"
    assert mock_llm.call_count == 2


def test_empty_file():

    response = client.post(
        "/analyze",
        data={"job_description": "Python Developer"},
        files={
            "resume_file": (
                "resume.txt",
                b"",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_wrong_file_type():

    response = client.post(
        "/analyze",
        data={"job_description": "Python Developer"},
        files={
            "resume_file": (
                "resume.pdf",
                b"Sample resume",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 415
