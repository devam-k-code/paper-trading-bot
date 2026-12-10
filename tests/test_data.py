import logging

import pandas as pd

from tradebot import data


def test_get_prices_second_call_reads_cache_without_download(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # cache lives in a relative "data/" folder
    dates = pd.date_range("2024-01-01", periods=5, freq="D")
    downloads = []

    def fake_download(ticker, start, end):
        downloads.append(ticker)
        return pd.DataFrame({("Close", ticker): [1.0, 2.0, 3.0, 4.0, 5.0]}, index=dates)

    monkeypatch.setattr(data.yf, "download", fake_download)

    first = data.get_prices("AAPL", "2024-01-01", "2024-01-06")
    second = data.get_prices("AAPL", "2024-01-01", "2024-01-06")

    assert downloads == ["AAPL"]  # only the first call hits yfinance
    assert (tmp_path / "data" / "AAPL_2024-01-01_2024-01-06.csv").exists()
    assert list(second) == list(first) == [1.0, 2.0, 3.0, 4.0, 5.0]


def test_get_prices_logs_download_on_cache_miss(tmp_path, monkeypatch, caplog):
    monkeypatch.chdir(tmp_path)
    dates = pd.date_range("2024-01-01", periods=3, freq="D")

    def fake_download(ticker, start, end):
        return pd.DataFrame({("Close", ticker): [1.0, 2.0, 3.0]}, index=dates)

    monkeypatch.setattr(data.yf, "download", fake_download)

    with caplog.at_level(logging.INFO, logger="tradebot.data"):
        data.get_prices("MSFT", "2024-01-01", "2024-01-04")

    assert "downloading MSFT from 2024-01-01 to 2024-01-04" in caplog.text
