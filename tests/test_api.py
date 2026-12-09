from fastapi.testclient import TestClient
from main import app
from jobfeed.feed import load, search

client = TestClient(app)
JOBS = load()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_default_jobs_endpoint():
    response = client.get("/jobs")
    assert response.status_code == 200
    assert response.json() == search(JOBS)


def test_combined_search_endpoint():
    response = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"},
    )
    assert response.status_code == 200
    assert response.json() == search(
        JOBS, city="Pune", role_contains="analyst"
    )


def test_all_jobs_endpoint():
    response = client.get(
        "/jobs", params={"fresher_only": "false"}
    )
    assert response.status_code == 200
    assert response.json() == search(JOBS, fresher_only=False)


def test_no_results_endpoint():
    response = client.get(
        "/jobs", params={"city": "Unknown City"}
    )
    assert response.status_code == 200
    assert response.json() == []


def test_invalid_boolean_parameter():
    response = client.get(
        "/jobs", params={"fresher_only": "invalid"}
    )
    assert response.status_code == 422
