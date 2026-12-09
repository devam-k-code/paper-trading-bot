import run_backtest


def test_parse_args_defaults():
    args = run_backtest.parse_args([])

    assert args.ticker == "AAPL"
    assert args.start == "2020-01-01"
    assert args.end == "2026-01-01"


def test_parse_args_overrides():
    args = run_backtest.parse_args(
        ["--ticker", "MSFT", "--start", "2021-01-01", "--end", "2024-06-30"]
    )

    assert args.ticker == "MSFT"
    assert args.start == "2021-01-01"
    assert args.end == "2024-06-30"
