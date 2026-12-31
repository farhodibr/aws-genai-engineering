import pytest

from src.aws_genai.ticker_lookup import build_ticker_mapping, resolve_ticker


def test_build_ticker_mapping():
    ticker_data = {
        "0": {"cik_str": 320193, "ticker": "AAPL", "title": "Apple Inc."},
        "1": {"cik_str": 789019, "ticker": "MSFT", "title": "Microsoft Corporation"},
    }

    expected = {"AAPL": 320193, "MSFT": 789019}

    actual = build_ticker_mapping(ticker_data)

    assert expected == actual


@pytest.mark.parametrize("ticker", [" Aapl", " aapl ", "aaPL "])
def test_resolve_ticker(ticker):

    ticker_mapping = {"AAPL": 320193, "MSFT": 789019}

    actual = resolve_ticker(ticker, ticker_mapping)

    assert actual == 320193


def test_unknown_ticker():
    ticker_mapping = {"AAPL": 320193, "MSFT": 789019}
    ticker_norm = "320193"
    with pytest.raises(ValueError, match=f"Unknown ticker: {ticker_norm}"):
        resolve_ticker(ticker_norm, ticker_mapping)


@pytest.mark.parametrize("ticker_int", [320193, 12.5, None, True])
def test_invalid_ticker_type(ticker_int):
    ticker_mapping = {"AAPL": 320193, "MSFT": 789019}

    with pytest.raises(TypeError, match="Ticker must be a string"):
        resolve_ticker(ticker_int, ticker_mapping)
