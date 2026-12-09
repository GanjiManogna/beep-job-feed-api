
"""HTTP API for the fresher job feed."""

from pathlib import Path

from fastapi import FastAPI, Query

from jobfeed.feed import load, search


app = FastAPI(
    title="Job Feed API",
    description="Search and filter cleaned job listings.",
    version="1.0.0",
)

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

jobs = load(DATA_PATH)


@app.get("/")
def root():
    return {
        "name": "Job Feed API",
        "status": "running",
        "documentation": "/docs",
        "search_endpoint": "/jobs",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(
        default=None,
        description="Filter by city",
    ),
    q: str | None = Query(
        default=None,
        description="Search by job title",
    ),
    fresher_only: bool = Query(
        default=True,
        description="Return only fresher-eligible jobs",
    ),
):
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )
