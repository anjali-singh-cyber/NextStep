import httpx

from app.config.settings import RAPIDAPI_KEY, RAPIDAPI_HOST

BASE_URL = "https://jsearch.p.rapidapi.com/search-v2"


def get_opportunities(query: str):
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
        "Content-Type": "application/json",
    }

    params = {
        "query": query,
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    response = httpx.get(
        BASE_URL,
        headers=headers,
        params=params,
        timeout=20,
    )

    response.raise_for_status()

    json_data = response.json()
    data = json_data["data"]["jobs"]

    opportunities = []

    for job in data:
        opportunities.append(
            {
                "company": job.get("employer_name", "Unknown"),
                "role": job.get("job_title", "Unknown"),
                "location": (
                    job.get("job_city")
                    or job.get("job_state")
                    or job.get("job_country")
                    or "Remote"
                ),
                "apply_link": (
                    job.get("job_apply_link")
                    or job.get("job_google_link")
                    or ""
                ),
            }
        )

    return opportunities