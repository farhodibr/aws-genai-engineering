import json
import os
from datetime import UTC, datetime
from pathlib import Path

import requests


def build_company_facts_url(cik_code: int) -> str:
    """Build the SEC Company Facts API URL for a given CIK."""

    if not isinstance(cik_code, int):
        raise TypeError("CIK must be an integer")

    if not 1 <= cik_code <= 9_999_999_999:
        raise ValueError("CIK must be a positive integer with at most 10 digits")

    cik_code_padded_str = str(cik_code).zfill(10)
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik_code_padded_str}.json"

    return url


def fetch_sec_json(url: str) -> dict:
    """Retrieve JSON data from an SEC API endpoint."""
    user_agent = os.getenv("SEC_USER_AGENT")
    if not user_agent:
        raise ValueError("SEC_USER_AGENT environment variable is not set")

    headers = {"User-Agent": user_agent}
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    data = response.json()

    return data


def fetch_company_facts(cik_code: int) -> dict:
    "Retrive company's financial facts from SEC API"

    url = build_company_facts_url(cik_code)
    return fetch_sec_json(url)


def save_company_facts(data: dict, ticker: str, base_dir: Path = Path("data")) -> None:
    """Save raw SEC company facts to a local JSON file."""
    current_time = datetime.now(UTC)
    timestamp = current_time.strftime("%Y-%m-%dT%H%M%S_%fZ")
    directory = base_dir / "raw" / "sec" / ticker.upper() / timestamp
    directory.mkdir(parents=True, exist_ok=True)
    file_path = directory / "companyfacts.json"
    meta_file_path = directory / "metadata.json"

    metadata = {
        "ticker": ticker,
        "cik": data.get("cik"),
        "company_name": data.get("entityName"),
        "source": "SEC EDGAR",
        "source_url": build_company_facts_url(data.get("cik")),
        "retrieved_at": current_time.isoformat(),
        "file_name": "companyfacts.json",
    }
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    with open(meta_file_path, "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)
