import pandas as pd
import pytest

import run_backtest


def test_parse_args_rejects_start_after_end(capsys):
    with pytest.raises(SystemExit):
        run_backtest.parse_args(["--start", "2025-01-01", "--end", "2024-01-01"])

    assert "--start must be before --end" in capsys.readouterr().err


def test_parse_args_rejects_start_equal_to_end():
    with pytest.raises(SystemExit):
        run_backtest.parse_args(["--start", "2024-01-01", "--end", "2024-01-01"])


def test_parse_args_rejects_negative_cost():
    with pytest.raises(SystemExit):
        run_backtest.parse_args(["--cost", "-0.001"])


def test_parse_args_defaults():
    args = run_backtest.parse_args([])

    assert args.ticker == "AAPL"
    assert args.start == "2020-01-01"
    assert args.end == "2026-01-01"
    assert args.cost == 0.0


def test_parse_args_overrides():
    args = run_backtest.parse_args(
        ["--ticker", "MSFT", "--start", "2021-01-01", "--end", "2024-06-30"]
    )

    assert args.ticker == "MSFT"
    assert args.start == "2021-01-01"
    assert args.end == "2024-06-30"


def test_parse_args_cost_override():
    args = run_backtest.parse_args(["--cost", "0.001"])

    assert args.cost == 0.001


def test_parse_args_rejects_short_not_less_than_long(capsys):
    with pytest.raises(SystemExit):
        run_backtest.parse_args(["--short", "50", "--long", "20"])

    assert "--short must be less than --long" in capsys.readouterr().err


def test_parse_args_rejects_short_equal_to_long():
    with pytest.raises(SystemExit):
        run_backtest.parse_args(["--short", "30", "--long", "30"])


def test_parse_args_ma_defaults():
    args = run_backtest.parse_args([])

    assert args.short == 20
    assert args.long == 50


def test_parse_args_ma_overrides():
    args = run_backtest.parse_args(["--short", "10", "--long", "100"])

    assert args.short == 10
    assert args.long == 100


def test_parse_args_out_defaults():
    args = run_backtest.parse_args([])

    assert args.out == "backtest.png"


def test_parse_args_out_override():
    args = run_backtest.parse_args(["--out", "results/aapl.png"])

    assert args.out == "results/aapl.png"


def test_main_prints_rsi_and_saves_plot(monkeypatch, capsys, tmp_path):
    prices = pd.Series(range(1, 101), dtype=float)
    monkeypatch.setattr(run_backtest, "get_prices", lambda ticker, start, end: prices)
    out = tmp_path / "backtest.png"

    run_backtest.main(["--out", str(out)])

    output = capsys.readouterr().out
    assert "RSI (14)  last: 100.00" in output
    assert any(line.startswith("RSI signals (14)  return:") for line in output.splitlines())
    assert out.exists()


def test_main_passes_cost_to_backtest(monkeypatch, tmp_path):
    prices = pd.Series(range(1, 101), dtype=float)
    monkeypatch.setattr(run_backtest, "get_prices", lambda ticker, start, end: prices)
    costs = []

    def fake_backtest(prices, signals, cost=0.0):
        costs.append(cost)
        return prices

    monkeypatch.setattr(run_backtest, "backtest", fake_backtest)

    run_backtest.main(["--cost", "0.005", "--out", str(tmp_path / "backtest.png")])

    assert costs == [0.005, 0.005, 0.005]
