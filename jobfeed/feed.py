
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join(city.split()).casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts."""
    e = experience.strip().casefold()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts using company, title and city."""
    seen, out = set(), []

    for j in jobs:
        k = (
            " ".join(j["company"].split()).casefold(),
            " ".join(j["title"].split()).casefold(),
            normalize_city(j["city"]).casefold(),
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search unique jobs by city, role and fresher eligibility."""

    results = [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
    ]

    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    if city and city.strip():
        target_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if job["city"].casefold() == target_city
        ]

    if role_contains and role_contains.strip():
        query = role_contains.strip().casefold()
        results = [
            job for job in results
            if query in job["title"].casefold()
        ]

    return sorted(
        results,
        key=lambda job: job.get("posted_on") or "",
        reverse=True,
    )
