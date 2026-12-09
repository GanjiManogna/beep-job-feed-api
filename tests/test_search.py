from jobfeed.feed import load, search, is_fresher

JOBS = load()


def test_default_fresher_filter():
    results = search(JOBS)
    assert results
    assert all(is_fresher(job) for job in results)


def test_include_experienced_jobs():
    results = search(JOBS, fresher_only=False)
    assert len(results) > len(search(JOBS))
    assert any(not is_fresher(job) for job in results)


def test_city_filter():
    results = search(JOBS, city="Pune")
    assert results
    assert all(job["city"] == "Pune" for job in results)


def test_city_alias():
    assert search(JOBS, city="Bangalore") == search(
        JOBS, city="Bengaluru"
    )


def test_role_filter():
    results = search(JOBS, role_contains="analyst")
    assert results
    assert all("analyst" in j["title"].casefold() for j in results)


def test_combined_filters():
    results = search(JOBS, city="Pune", role_contains="analyst")
    assert results
    assert all(
        j["city"] == "Pune" and "analyst" in j["title"].casefold()
        for j in results
    )


def test_case_insensitive_search():
    assert search(JOBS, city="PUNE", role_contains="ANALYST") == search(
        JOBS, city="pune", role_contains="analyst"
    )


def test_newest_first():
    dates = [j["posted_on"] for j in search(JOBS)]
    assert dates == sorted(dates, reverse=True)


def test_no_matching_jobs():
    assert search(JOBS, city="Unknown City") == []


def test_empty_dataset():
    assert search([]) == []


def test_no_duplicate_results():
    results = search(JOBS, fresher_only=False)
    keys = [
        (
            " ".join(j["company"].split()).casefold(),
            " ".join(j["title"].split()).casefold(),
            j["city"].casefold(),
        )
        for j in results
    ]
    assert len(keys) == len(set(keys))
