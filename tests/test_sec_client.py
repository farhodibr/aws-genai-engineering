import pytest

from src.aws_genai.sec_client import build_company_facts_url


def test_build_company_facts_url():
    expected = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json"
    actual = build_company_facts_url(320193)

    assert actual == expected


def test_invalid_cik_type():
    with pytest.raises(TypeError, match="CIK must be an integer"):
        build_company_facts_url("Apple")


@pytest.mark.parametrize("cik_code", [0, -123, 123456789012])
def test_invalid_cik_value(cik_code):
    with pytest.raises(
        ValueError, match="CIK must be a positive integer with at most 10 digits"
    ):
        build_company_facts_url(cik_code)
