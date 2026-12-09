# Notes

**What broke**
- `min_years` took the last number, so "0-2 yrs" counted as 2 and "1-3 years" as 3. It now takes the first number.
- `normalize_city` looked up aliases case-sensitively, so "bangalore" worked but "Bangalore" did not.
- `dedupe` compared raw strings, so "DATA ANALYST"/"pune" didn't match "Data Analyst"/"Pune". Its key is now lowercased, with the city normalized.

**What I changed**
- Fixed the three functions above in `jobfeed/feed.py`. The tests are untouched and all 3 pass.
- Added `search(jobs, city, role_contains, fresher_only)`. It dedupes, normalizes cities and filters. It returns jobs newest first.
- Added `jobfeed/server.py`: `GET /jobs?city=Pune&q=analyst` using only the standard library (`python -m jobfeed.server`).

**What I threw away**
- Flask/FastAPI: one JSON route doesn't need a dependency. Not deployed. Frontend track not done.
