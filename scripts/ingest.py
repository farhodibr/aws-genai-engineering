import argparse

from dotenv import load_dotenv

from src.aws_genai.sec_client import fetch_company_facts, save_company_facts
from src.aws_genai.ticker_lookup import (
    build_ticker_mapping,
    fetch_company_tickers,
    resolve_ticker,
)


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Download financial data from SEC EDGAR"
    )

    parser.add_argument(
        "--ticker",
        type=str,
        required=True,
        help="Enter stock ticker, for example AAPL or MSFT",
    )

    args = parser.parse_args()
    ticker = args.ticker.strip().upper()
    tickers_data = fetch_company_tickers()
    ticker_mapping = build_ticker_mapping(tickers_data)
    cik = resolve_ticker(ticker, ticker_mapping)

    print(f"Ticker: {ticker}")
    print(f"CIK: {cik}")

    company_facts = fetch_company_facts(cik)
    save_company_facts(company_facts, ticker)
    print("Financial data saved successfully")


if __name__ == "__main__":
    main()
