import run_backtest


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


def test_parse_args_out_defaults():
    args = run_backtest.parse_args([])

    assert args.out == "backtest.png"


def test_parse_args_out_override():
    args = run_backtest.parse_args(["--out", "results/aapl.png"])

    assert args.out == "results/aapl.png"
