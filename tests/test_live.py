import pandas as pd
import pytest

from tradebot import live


def test_todays_signal_returns_last_crossover(monkeypatch):
    prices = pd.Series(range(1, 61), dtype=float)  # steadily rising, 60 days
    calls = []

    def fake_get_prices(ticker, start, end, use_cache=True):
        calls.append((ticker, use_cache))
        return prices

    monkeypatch.setattr(live, "get_prices", fake_get_prices)

    signal = live.todays_signal("SPY")

    assert signal == 1  # short MA (20) sits above long MA (50) on a rising series
    assert calls == [("SPY", False)]


def test_todays_signal_returns_zero_when_falling(monkeypatch):
    prices = pd.Series(range(60, 0, -1), dtype=float)  # steadily falling
    monkeypatch.setattr(live, "get_prices", lambda *args, **kwargs: prices)

    assert live.todays_signal("SPY") == 0


def test_todays_signal_raises_on_empty_prices(monkeypatch):
    monkeypatch.setattr(live, "get_prices", lambda *args, **kwargs: pd.Series(dtype=float))

    with pytest.raises(ValueError, match="no price data"):
        live.todays_signal("SPY")


def test_main_prints_todays_signal_for_ticker(monkeypatch, capsys):
    calls = []

    def fake_todays_signal(ticker):
        calls.append(ticker)
        return 1

    monkeypatch.setattr(live, "todays_signal", fake_todays_signal)

    live.main(["--ticker", "SPY"])

    assert calls == ["SPY"]
    assert capsys.readouterr().out == "1\n"


def test_main_exits_1_with_error_when_no_price_data(monkeypatch, capsys):
    def fake_todays_signal(ticker):
        raise ValueError(f"no price data returned for {ticker}")

    monkeypatch.setattr(live, "todays_signal", fake_todays_signal)

    with pytest.raises(SystemExit) as exc:
        live.main(["--ticker", "SPY"])

    captured = capsys.readouterr()
    assert exc.value.code == 1
    assert captured.out == ""
    assert "error: no price data returned for SPY" in captured.err
