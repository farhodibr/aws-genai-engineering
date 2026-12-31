import json
from pathlib import Path

if __name__ == "__main__":
    base_dir = Path("data") / "raw" / "sec" / "AAPL"

    snapshot_dirs = [item for item in base_dir.iterdir() if item.is_dir()]

    if not snapshot_dirs:
        raise FileNotFoundError("No financial snapshots found for AAPL")

    latest_snapshot = max(snapshot_dirs)

    file_path = latest_snapshot / "companyfacts.json"

    with open(file_path, "r", encoding="utf-8") as file:
        company_data = json.load(file)

    print(company_data.keys())
    print(company_data.get("cik"))
    print(company_data.get("entityName"))
    print(company_data.get("facts").keys())

    us_gaap = company_data["facts"]["us-gaap"]
    print(len(us_gaap))
    us_gaap_concepts = list(us_gaap.keys())
    print(us_gaap_concepts[:10])
    net_income = us_gaap.get("NetIncomeLoss")
    print(net_income.keys())
    print(net_income.get("label"))
    print(net_income.get("description"))
    print(net_income.get("units").keys())
    net_income_usd = net_income.get("units").get("USD")
    print(type(net_income_usd))
    print(len(net_income_usd))
    print(net_income_usd[0])

    annual_records = []

    for record in net_income_usd:
        if record["form"] == "10-K":
            annual_records.append(record)

    print(len(annual_records))
    print(annual_records[:3])
