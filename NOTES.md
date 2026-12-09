# Implementation Notes
- City aliases failed because lookup was case-sensitive; added case and whitespace normalization.
- Experience parsing used the last number; changed it to select the minimum.
- Duplicate detection compared raw strings; normalized company, title and city keys.
- Preserved first-occurrence deduplication, ignoring URL tracking differences.
- Added case-insensitive search with fresher filtering and newest-first sorting.
- Exposed GET /jobs using FastAPI with city, q and fresher_only parameters.
- Original tests unchanged; all 20 tests passed, including 17 new tests.
- Discarded the faulty parsing and comparison logic; no dataset records manually removed.
- One dependency deprecation warning remains; hidden tests are unavailable.
