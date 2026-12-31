import json

from src.aws_genai.sec_client import save_company_facts


def test_company_directory_created(tmp_path):
    data = {"cik": 320193, "entityName": "Apple Inc."}

    save_company_facts(data, "AAPL", base_dir=tmp_path)

    expected_directory = tmp_path / "raw" / "sec" / "AAPL"

    assert expected_directory.is_dir()
    timestamps_dirs = list(expected_directory.iterdir())
    assert len(timestamps_dirs) == 1
    timestamps_dir = timestamps_dirs[0]
    assert timestamps_dir.is_dir()
    assert (timestamps_dir / "companyfacts.json").is_file()
    assert (timestamps_dir / "metadata.json").is_file()
    with open(timestamps_dir / "companyfacts.json", "r", encoding="utf-8") as file:
        saved_data = json.load(file)
    assert saved_data == data

    with open(timestamps_dir / "metadata.json", "r", encoding="utf-8") as file:
        metadata = json.load(file)
    assert metadata["ticker"] == "AAPL"
    assert metadata["cik"] == 320193
    assert metadata["company_name"] == "Apple Inc."
    assert metadata["source"] == "SEC EDGAR"
