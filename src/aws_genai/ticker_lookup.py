from src.aws_genai.sec_client import fetch_sec_json

SEC_TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"


def fetch_company_tickers() -> dict:
    """Retrieve company ticker and CIK mappings from SEC EDGAR."""

    return fetch_sec_json(SEC_TICKERS_URL)


def build_ticker_mapping(ticker_data: dict) -> dict:
    """Create a mapping of company tickers to SEC CIK numbers."""

    return {record["ticker"]: record["cik_str"] for record in ticker_data.values()}


def resolve_ticker(ticker: str, ticker_mapping: dict) -> int:
    if not isinstance(ticker, str):
        raise TypeError("Ticker must be a string")

    ticker_norm = ticker.strip().upper()
    cik = ticker_mapping.get(ticker_norm)
    if cik is None:
        raise ValueError(f"Unknown ticker: {ticker_norm}")

    return cik


if __name__ == "__main__":
    ticker_data = fetch_company_tickers()
    print(type(ticker_data))
    print(len(ticker_data))
    print(list(ticker_data.values())[:3])

    ticker_mapping = build_ticker_mapping(ticker_data)
    print(ticker_mapping["AAPL"])
    print(ticker_mapping["MSFT"])
    print(ticker_mapping["GOOGL"])
