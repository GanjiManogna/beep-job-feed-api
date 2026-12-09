# Job Feed API

A Python and FastAPI backend developed for the Beep Engineering hiring assignment. It cleans, deduplicates and searches fictional job listings, with fresher-friendly filtering.

## Features

- Case-insensitive city normalization and alias resolution
- Minimum experience extraction from experience ranges
- Duplicate job detection
- Fresher eligibility filtering
- City and job-title search
- Newest-first sorting
- REST API with interactive Swagger documentation

## Dataset Results

| Metric | Count |
|---|---:|
| Original job records | 325 |
| Duplicate records removed | 94 |
| Unique jobs | 231 |
| Fresher-eligible unique jobs | 164 |

The dataset contains fictional job listings supplied with the assignment.

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- HTTPX
- JSON

## Getting Started

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the API:

```bash
python -m uvicorn main:app --reload
```

Open the interactive documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /health | Health check |
| GET | /jobs | Fresher-eligible jobs |
| GET | /jobs?city=Pune | Filter by city |
| GET | /jobs?q=analyst | Search by job title |
| GET | /jobs?city=Pune&q=analyst | Combined search |
| GET | /jobs?fresher_only=false | All unique jobs |

## Testing

```bash
python -m pytest -v
```

Verified locally: 20 passed, 1 dependency deprecation warning.

- 3 original assignment tests
- 11 additional search tests
- 6 API endpoint tests

The original assignment tests were not modified.

## Project Structure

```text
job-feed-starter/
  data/
    jobs.json
  jobfeed/
    feed.py
  tests/
    test_feed.py
    test_search.py
    test_api.py
  main.py
  requirements.txt
  ISSUE.md
  NOTES.md
  README.md
  .gitignore
```

## Implementation Notes

See NOTES.md for bug fixes, implementation decisions and limitations.

## Author

Manogna Ganji

Portfolio: https://manognaganji.vercel.app/

GitHub: https://github.com/GanjiManogna

## Live Deployment

- Production API: https://beep-job-feed-api-tau.vercel.app/
- Swagger UI: https://beep-job-feed-api-tau.vercel.app/docs
- Example search: https://beep-job-feed-api-tau.vercel.app/jobs?city=Pune&q=analyst
- Health check: https://beep-job-feed-api-tau.vercel.app/health
